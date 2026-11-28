import asyncio
import os
import time

import httpx

PROBE_TIMEOUT = float(os.environ.get("PROBE_TIMEOUT", "5"))
PROBE_CONCURRENCY = int(os.environ.get("PROBE_CONCURRENCY", "10"))
PROBE_MAX_BODY = int(os.environ.get("PROBE_MAX_BODY", str(64 * 1024)))
USER_AGENT = "cortexdev-portal-check/1.0"


def classify(code, accept):
    if code is None:
        return "offline"
    if code in accept:
        return "online" if 200 <= code < 300 else "auth"
    return "offline"


def _verify():
    # CAs del sistema: validan el comodin publico Let's Encrypt (*.cortexdev.win).
    return True


async def probe_one(client, service):
    url = service.get("probe_url") or service["url"]
    method = (service.get("method") or "GET").upper()
    timeout = httpx.Timeout(float(service.get("timeout") or PROBE_TIMEOUT))
    read_body = bool(service.get("read_body"))
    max_body = int(service.get("max_body_bytes") or PROBE_MAX_BODY)
    started = time.perf_counter()
    try:
        async with client.stream(method, url, timeout=timeout) as response:
            code = response.status_code
            if read_body:
                read = 0
                async for chunk in response.aiter_bytes():
                    read += len(chunk)
                    if read >= max_body:
                        break
        latency = int((time.perf_counter() - started) * 1000)
        state = classify(code, service["accept_set"])
        return {
            "ok": 1 if state in ("online", "auth") else 0,
            "state": state,
            "code": code,
            "latency_ms": latency,
            "error": None,
        }
    except Exception as exc:  # timeouts, DNS, TLS, connection refused...
        latency = int((time.perf_counter() - started) * 1000)
        return {
            "ok": 0,
            "state": "offline",
            "code": None,
            "latency_ms": latency,
            "error": f"{type(exc).__name__}: {exc}"[:200],
        }


async def probe_all(services):
    timeout = httpx.Timeout(PROBE_TIMEOUT)
    limits = httpx.Limits(max_connections=PROBE_CONCURRENCY + 5)
    semaphore = asyncio.Semaphore(PROBE_CONCURRENCY)

    async with httpx.AsyncClient(
        verify=_verify(),
        timeout=timeout,
        follow_redirects=False,
        headers={"User-Agent": USER_AGENT},
        limits=limits,
    ) as client:

        async def run(service):
            async with semaphore:
                return await probe_one(client, service)

        return await asyncio.gather(*(run(service) for service in services))
