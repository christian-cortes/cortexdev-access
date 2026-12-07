"""Proyectos externos: catálogo editable en SQLite y estado independiente."""
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from . import db, notify, probe, status

SEED_PATH = Path(__file__).resolve().parent.parent / "external-projects.yml"


def seed():
    with db.db() as conn:
        seeded = conn.execute("SELECT 1 FROM meta WHERE key = 'external_seeded'").fetchone()
        icons_seeded = conn.execute(
            "SELECT 1 FROM meta WHERE key = 'external_icons_seeded'"
        ).fetchone()
        timeout_seeded = conn.execute(
            "SELECT 1 FROM meta WHERE key = 'external_timeout_seeded'"
        ).fetchone()
        if seeded and icons_seeded and timeout_seeded:
            return
        with SEED_PATH.open(encoding="utf-8") as handle:
            groups = yaml.safe_load(handle)
        for group in groups:
            for project in group["projects"]:
                if not seeded:
                    conn.execute(
                        """INSERT INTO external_projects
                               (company, name, url, local_slug, timeout)
                           VALUES (?, ?, ?, ?, ?)""",
                        (group["company"], project["name"], project["url"],
                         project.get("local_slug"), project.get("timeout")),
                    )
                else:
                    if not icons_seeded and project.get("local_slug"):
                        conn.execute(
                            """UPDATE external_projects SET local_slug = ?
                               WHERE company = ? AND url = ? AND local_slug IS NULL""",
                            (project["local_slug"], group["company"], project["url"]),
                        )
                    if not timeout_seeded and project.get("timeout") is not None:
                        conn.execute(
                            """UPDATE external_projects SET timeout = ?
                               WHERE company = ? AND url = ? AND timeout IS NULL""",
                            (project["timeout"], group["company"], project["url"]),
                        )
        if not seeded:
            conn.execute("INSERT INTO meta (key, value) VALUES ('external_seeded', '1')")
        if not icons_seeded:
            conn.execute("INSERT INTO meta (key, value) VALUES ('external_icons_seeded', '1')")
        if not timeout_seeded:
            conn.execute("INSERT INTO meta (key, value) VALUES ('external_timeout_seeded', '1')")


def projects():
    with db.db() as conn:
        rows = conn.execute(
            """SELECT id, company, name, url, local_slug, active, state, state_since,
                      checked_url, checked_at, last_state, code, latency_ms, error,
                      failures, successes, icon_type, icon_checked_at, icon_checked_url,
                      timeout
               FROM external_projects WHERE active = 1 ORDER BY company COLLATE NOCASE, id"""
        ).fetchall()
    result = []
    for row in rows:
        item = dict(row)
        if item["url"] != item["checked_url"]:
            for key in ("state_since", "checked_at", "last_state", "code", "latency_ms", "error"):
                item[key] = None
            item["state"] = "unknown"
        result.append(item)
    return result


def stats():
    """Disponibilidad (24h/7d), latencia media y errores por proyecto."""
    now = datetime.now(timezone.utc)
    d24 = (now - timedelta(days=1)).replace(microsecond=0).isoformat()
    d7 = (now - timedelta(days=7)).replace(microsecond=0).isoformat()
    with db.db() as conn:
        rows = conn.execute(
            """
            SELECT project_id,
                   SUM(CASE WHEN ts >= ? AND ok = 1 THEN 1 ELSE 0 END) AS ok24,
                   SUM(CASE WHEN ts >= ? THEN 1 ELSE 0 END) AS total24,
                   SUM(CASE WHEN ts >= ? AND ok = 1 AND latency_ms IS NOT NULL
                            THEN latency_ms ELSE 0 END) AS lat24_sum,
                   SUM(CASE WHEN ts >= ? AND ok = 1 AND latency_ms IS NOT NULL
                            THEN 1 ELSE 0 END) AS lat24_n,
                   SUM(CASE WHEN ts >= ? AND ok = 0 THEN 1 ELSE 0 END) AS err24,
                   SUM(CASE WHEN ts >= ? AND ok = 1 THEN 1 ELSE 0 END) AS ok7,
                   SUM(CASE WHEN ts >= ? THEN 1 ELSE 0 END) AS total7
            FROM external_checks
            GROUP BY project_id
            """,
            (d24, d24, d24, d24, d24, d7, d7),
        ).fetchall()
    out = {}
    for row in rows:
        out[row["project_id"]] = {
            "availability_24h_pct": (
                round(row["ok24"] / row["total24"] * 100, 1) if row["total24"] else None
            ),
            "availability_7d_pct": (
                round(row["ok7"] / row["total7"] * 100, 1) if row["total7"] else None
            ),
            "avg_latency_24h_ms": (
                round(row["lat24_sum"] / row["lat24_n"]) if row["lat24_n"] else None
            ),
            "errors_24h": row["err24"] or 0,
        }
    return out


def icon(project_id):
    with db.db() as conn:
        return conn.execute(
            """SELECT icon_data, icon_type FROM external_projects
               WHERE id = ? AND active = 1 AND url = icon_checked_url
                 AND icon_data IS NOT NULL AND icon_type IS NOT NULL""",
            (project_id,),
        ).fetchone()


async def run_checks():
    items = projects()
    services = [
        {
            "url": item["url"],
            "accept_set": db.DEFAULT_ACCEPT,
            "read_body": True,
            "timeout": item["timeout"],
        }
        for item in items
    ]
    results = await probe.probe_all(services)
    events = []
    checked = []
    now = db.now_utc()
    with db.db() as conn:
        for item, result in zip(items, results):
            current = conn.execute(
                "SELECT * FROM external_projects WHERE id = ? AND active = 1 AND url = ?",
                (item["id"], item["url"]),
            ).fetchone()
            if not current:
                continue
            checked.append(
                (current["id"], result["ok"], result["code"], result["latency_ms"],
                 result["error"], result["state"])
            )
            changed_url = current["checked_url"] != current["url"]
            if changed_url:
                conn.execute(
                    "DELETE FROM external_checks WHERE project_id = ?",
                    (current["id"],),
                )
            old = "unknown" if changed_url else current["state"]
            failures = (0 if changed_url else current["failures"]) + 1 if not result["ok"] else 0
            successes = (0 if changed_url else current["successes"]) + 1 if result["ok"] else 0
            streak = [bool(result["ok"])] * min(
                successes if result["ok"] else failures,
                max(status.EXTERNAL_FAIL_THRESHOLD, status.EXTERNAL_OK_THRESHOLD),
            )
            new = status.advance(
                old, streak, result["state"],
                status.EXTERNAL_FAIL_THRESHOLD, status.EXTERNAL_OK_THRESHOLD,
            )
            since = now if changed_url or new != old else current["state_since"]
            conn.execute(
                """UPDATE external_projects SET state = ?, state_since = ?, checked_url = ?,
                   checked_at = ?, last_state = ?, code = ?, latency_ms = ?, error = ?,
                   failures = ?, successes = ? WHERE id = ?""",
                (new, since, current["url"], now, result["state"], result["code"],
                 result["latency_ms"], result["error"], failures, successes, current["id"]),
            )
            if new == "offline" and old != "offline":
                events.append(("service.down", current, result))
            elif old == "offline" and new in status.UP_STATES:
                events.append(("service.recovered", current, result))
    db.record_external_checks(checked, ts=now)
    for event, item, result in events:
        down = event == "service.down"
        scope = f"external-{item['id']}"
        notify.publish(
            "index", event,
            f"{item['name']} {'no responde' if down else 'recuperado'}",
            body=(f"{item['company']}: " + (
                result["error"] or f"Sin respuesta ({result['code'] or 'sin código'})."
                if down else "El proyecto vuelve a responder."
            )),
            url=item["url"], dedupe_key=scope, scope=scope,
        )
