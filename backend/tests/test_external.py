"""Pruebas del catálogo y los avisos de proyectos externos."""
import asyncio
import os
import sys
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import db, external, status  # noqa: E402


class ExternalTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        db.configure(str(Path(self.tmp.name) / "portal.db"))
        db.init_db()
        external.seed()
        with db.db() as conn:
            conn.execute("UPDATE external_projects SET active = 0 WHERE id != 1")

    def tearDown(self):
        db.configure(None)
        self.tmp.cleanup()

    def check(self, ok):
        async def fake(services):
            return [{
                "ok": int(ok), "state": "online" if ok else "offline",
                "code": 200 if ok else 503, "latency_ms": 1, "error": None,
            } for _ in services]

        with patch.object(external.probe, "probe_all", fake):
            asyncio.run(external.run_checks())

    def test_seed_once_preserves_edits_and_inactive_projects(self):
        with db.db() as conn:
            count = conn.execute("SELECT COUNT(*) FROM external_projects").fetchone()[0]
            conn.execute("UPDATE external_projects SET company = 'Otra', name = 'Editado' WHERE id = 1")
        external.seed()
        self.assertEqual(count, 21)
        self.assertEqual(len(external.projects()), 1)
        self.assertEqual(external.projects()[0]["company"], "Otra")
        self.assertEqual(external.projects()[0]["name"], "Editado")

    def test_down_and_recovery_only_notify_on_transition(self):
        with patch.object(external.notify, "publish") as publish:
            for _ in range(status.EXTERNAL_FAIL_THRESHOLD - 1):
                self.check(False)
            self.assertEqual(external.projects()[0]["state"], "unknown")
            publish.assert_not_called()
            self.check(False)
            self.check(False)
            self.assertEqual(external.projects()[0]["state"], "offline")
            self.assertEqual(publish.call_count, 1)
            self.assertEqual(publish.call_args.args[1], "service.down")
            self.assertEqual(publish.call_args.kwargs["scope"], "external-1")
            for _ in range(status.EXTERNAL_OK_THRESHOLD):
                self.check(True)
            self.assertEqual(external.projects()[0]["state"], "online")
            self.assertEqual(publish.call_count, 2)
            self.assertEqual(publish.call_args.args[1], "service.recovered")

    def test_external_fail_threshold_is_configurable(self):
        with patch.object(status, "EXTERNAL_FAIL_THRESHOLD", 4), \
                patch.object(external.notify, "publish") as publish:
            for _ in range(3):
                self.check(False)
            self.assertEqual(external.projects()[0]["state"], "unknown")
            publish.assert_not_called()
            self.check(False)
            self.assertEqual(external.projects()[0]["state"], "offline")
            self.assertEqual(publish.call_count, 1)
            self.assertEqual(publish.call_args.args[1], "service.down")

    def test_url_change_discards_old_status_and_streak(self):
        with patch.object(external.notify, "publish"):
            for _ in range(status.EXTERNAL_FAIL_THRESHOLD):
                self.check(False)
            with db.db() as conn:
                conn.execute("UPDATE external_projects SET url = 'https://new.example/' WHERE id = 1")
            self.assertEqual(external.projects()[0]["state"], "unknown")
            self.check(False)
            self.assertEqual(external.projects()[0]["state"], "unknown")

    def test_existing_catalog_receives_icons_once_without_overwriting_edits(self):
        with db.db() as conn:
            conn.execute("DELETE FROM meta WHERE key = 'external_icons_seeded'")
            conn.execute("UPDATE external_projects SET local_slug = NULL")
            conn.execute("UPDATE external_projects SET name = 'Renombrado' WHERE id = 1")
            conn.execute("UPDATE external_projects SET url = 'https://otro.example' WHERE id = 4")
            conn.execute("UPDATE external_projects SET local_slug = 'propio' WHERE id = 9")
        external.seed()
        with db.db() as conn:
            rows = {r["id"]: r["local_slug"] for r in conn.execute(
                "SELECT id, local_slug FROM external_projects"
            )}
            self.assertEqual(rows[1], "centro-apoyo")
            self.assertIsNone(rows[4])
            self.assertEqual(rows[9], "propio")
            conn.execute("UPDATE external_projects SET local_slug = NULL WHERE id = 1")
        external.seed()
        self.assertIsNone(external.projects()[0]["local_slug"])

    def test_edit_during_probe_does_not_save_outdated_result(self):
        async def fake(services):
            with db.db() as conn:
                conn.execute("UPDATE external_projects SET url = 'https://new.example/' WHERE id = 1")
            return [{"ok": 1, "state": "online", "code": 200, "latency_ms": 1, "error": None}]

        with patch.object(external.probe, "probe_all", fake):
            asyncio.run(external.run_checks())
        self.assertEqual(external.projects()[0]["state"], "unknown")
        self.assertIsNone(external.projects()[0]["checked_at"])

    def test_run_checks_records_history_and_uses_body_read(self):
        captured = {}

        async def fake(services):
            captured["services"] = services
            return [
                {"ok": 1, "state": "online", "code": 200, "latency_ms": 5, "error": None}
                for _ in services
            ]

        with patch.object(external.probe, "probe_all", fake):
            asyncio.run(external.run_checks())
        services = captured["services"]
        self.assertTrue(services)
        self.assertTrue(all(service["read_body"] for service in services))
        self.assertTrue(all("timeout" in service for service in services))
        with db.db() as conn:
            count = conn.execute("SELECT COUNT(*) FROM external_checks").fetchone()[0]
        self.assertEqual(count, len(services))

    def test_url_change_resets_history(self):
        with patch.object(external.notify, "publish"):
            self.check(False)
        with db.db() as conn:
            before = conn.execute(
                "SELECT COUNT(*) FROM external_checks WHERE project_id = 1"
            ).fetchone()[0]
        self.assertEqual(before, 1)
        with db.db() as conn:
            conn.execute("UPDATE external_projects SET url = 'https://new.example/' WHERE id = 1")
        with patch.object(external.notify, "publish"):
            self.check(True)
        with db.db() as conn:
            after = conn.execute(
                "SELECT COUNT(*) FROM external_checks WHERE project_id = 1"
            ).fetchone()[0]
        self.assertEqual(after, 1)

    def test_stats_computes_availability_and_latency(self):
        now = datetime.now(timezone.utc)
        recent = (now - timedelta(hours=1)).replace(microsecond=0).isoformat()
        old = (now - timedelta(days=3)).replace(microsecond=0).isoformat()
        with db.db() as conn:
            conn.executemany(
                """INSERT INTO external_checks
                       (project_id, ts, ok, code, latency_ms, error, state)
                   VALUES (?, ?, ?, ?, ?, ?, ?)""",
                [
                    (1, recent, 1, 200, 100, None, "online"),
                    (1, recent, 1, 200, 300, None, "online"),
                    (1, recent, 0, None, 500, "ReadTimeout", "offline"),
                    (1, old, 1, 200, 1000, None, "online"),
                ],
            )
        stats = external.stats()[1]
        self.assertEqual(stats["availability_24h_pct"], 66.7)
        self.assertEqual(stats["availability_7d_pct"], 75.0)
        self.assertEqual(stats["avg_latency_24h_ms"], 200)
        self.assertEqual(stats["errors_24h"], 1)

    def test_stats_empty_when_no_history(self):
        stats = external.stats()
        self.assertEqual(stats, {})


if __name__ == "__main__":
    unittest.main()
