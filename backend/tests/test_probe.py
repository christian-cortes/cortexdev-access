"""Pruebas del sondeo: lectura de cuerpo y clasificación con timeout."""
import asyncio
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import httpx  # noqa: E402

from app import probe  # noqa: E402


def run(coro):
    return asyncio.run(coro)


def probe_with(handler, service):
    async def main():
        transport = httpx.MockTransport(handler)
        async with httpx.AsyncClient(transport=transport, follow_redirects=False) as client:
            return await probe.probe_one(client, service)

    return run(main())


class ProbeTests(unittest.TestCase):
    def test_reads_body_and_classifies_online(self):
        async def handler(request):
            return httpx.Response(200, content=b"<html>login</html>")

        result = probe_with(handler, {
            "url": "https://example.test/",
            "accept_set": [200],
            "read_body": True,
            "max_body_bytes": 1024,
            "timeout": 5,
        })
        self.assertEqual(result["ok"], 1)
        self.assertEqual(result["state"], "online")
        self.assertEqual(result["code"], 200)
        self.assertIsNone(result["error"])

    def test_read_timeout_is_offline(self):
        async def handler(request):
            raise httpx.ReadTimeout("cuerpo colgado", request=request)

        result = probe_with(handler, {
            "url": "https://example.test/",
            "accept_set": [200],
            "read_body": True,
            "timeout": 5,
        })
        self.assertEqual(result["ok"], 0)
        self.assertEqual(result["state"], "offline")
        self.assertIsNone(result["code"])
        self.assertIn("ReadTimeout", result["error"])

    def test_header_only_without_read_body(self):
        async def handler(request):
            return httpx.Response(204)

        result = probe_with(handler, {
            "url": "https://example.test/",
            "accept_set": [200, 204],
            "timeout": 5,
        })
        self.assertEqual(result["ok"], 1)
        self.assertEqual(result["state"], "online")
        self.assertEqual(result["code"], 204)

    def test_auth_code_is_available(self):
        async def handler(request):
            return httpx.Response(401)

        result = probe_with(handler, {
            "url": "https://example.test/",
            "accept_set": [200, 401],
            "read_body": True,
            "timeout": 5,
        })
        self.assertEqual(result["ok"], 1)
        self.assertEqual(result["state"], "auth")


if __name__ == "__main__":
    unittest.main()
