from __future__ import annotations

from collections import defaultdict, deque
import time
from typing import Deque, DefaultDict, Dict, Optional

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import JSONResponse

DEFAULT_BASELINE = {
    "allowed_methods": {"GET", "POST", "OPTIONS"},
    "expected_paths": {
        "/health",
        "/chat",
        "/qa",
        "/qa/",
        "/docs",
        "/openapi.json",
        "/redoc",
    },
    "max_requests_per_minute": 120,
    "max_failed_requests_per_minute": 20,
}


class BaselineMonitor:
    def __init__(self, baseline: Optional[Dict[str, object]] = None) -> None:
        self.baseline = {**DEFAULT_BASELINE, **(baseline or {})}
        self.history: DefaultDict[str, Deque[tuple[float, int]]] = defaultdict(deque)

    def evaluate(self, client_ip: str, method: str, path: str, status_code: int) -> Optional[str]:
        allowed_methods = self.baseline["allowed_methods"]
        expected_paths = self.baseline["expected_paths"]
        max_requests = int(self.baseline["max_requests_per_minute"])
        max_failed = int(self.baseline["max_failed_requests_per_minute"])

        if method not in allowed_methods:
            return "unsupported_method"
        if path not in expected_paths and not path.startswith("/static"):
            return "unexpected_path"

        now = time.monotonic()
        bucket = self.history[client_ip]
        while bucket and now - bucket[0][0] > 60:
            bucket.popleft()

        bucket.append((now, status_code))
        if len(bucket) > max_requests:
            return "rate_limit_exceeded"

        failed_recent = sum(1 for _, code in bucket if code >= 500)
        if failed_recent > max_failed:
            return "error_spike"

        return None


class BaselineMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, baseline: Optional[Dict[str, object]] = None) -> None:
        super().__init__(app)
        self.monitor = BaselineMonitor(baseline)

    async def dispatch(self, request: Request, call_next):
        start = time.monotonic()
        client_ip = request.client.host if request.client else "unknown"
        method = request.method
        path = request.url.path

        response = await call_next(request)
        elapsed_ms = int((time.monotonic() - start) * 1000)
        status_code = response.status_code

        anomaly = self.monitor.evaluate(client_ip, method, path, status_code)
        response.headers["X-Security-Baseline-Status"] = anomaly or "normal"
        response.headers["X-Request-Latency-MS"] = str(elapsed_ms)

        if anomaly:
            return JSONResponse(
                status_code=429,
                content={
                    "detail": f"Security baseline anomaly detected: {anomaly}",
                    "status": "anomalous",
                },
            )

        return response
