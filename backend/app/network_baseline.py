from __future__ import annotations

from collections import defaultdict, deque
import logging
import time
from typing import Deque, DefaultDict, Dict, Optional, Set

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logger = logging.getLogger("security.network_baseline")

DEFAULT_BASELINE: Dict[str, object] = {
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
    "expected_path_prefixes": {"/payments/", "/static/"},
    "max_requests_per_minute": 120,
    "max_failed_requests_per_minute": 20,
}


class BaselineMonitor:
    """Process-local, configurable request baseline for anomaly flagging.

    This is detection/telemetry, not a distributed IDS or an authorization control.
    Deployments with multiple workers should export these events to shared monitoring.
    """

    def __init__(self, baseline: Optional[Dict[str, object]] = None) -> None:
        self.baseline = {**DEFAULT_BASELINE, **(baseline or {})}
        self.history: DefaultDict[str, Deque[tuple[float, int]]] = defaultdict(deque)

    def evaluate(self, client_ip: str, method: str, path: str, status_code: int) -> Optional[str]:
        allowed_methods = self.baseline["allowed_methods"]
        expected_paths = self.baseline["expected_paths"]
        path_prefixes = self.baseline["expected_path_prefixes"]
        max_requests = int(self.baseline["max_requests_per_minute"])
        max_failed = int(self.baseline["max_failed_requests_per_minute"])

        anomaly = None
        if method not in allowed_methods:
            anomaly = "unsupported_method"
        elif path not in expected_paths and not any(path.startswith(prefix) for prefix in path_prefixes):
            anomaly = "unexpected_path"

        now = time.monotonic()
        bucket = self.history[client_ip]
        while bucket and now - bucket[0][0] > 60:
            bucket.popleft()
        bucket.append((now, status_code))

        if anomaly is None and len(bucket) > max_requests:
            anomaly = "rate_limit_exceeded"
        failed_recent = sum(1 for _, code in bucket if code >= 500)
        if anomaly is None and failed_recent > max_failed:
            anomaly = "error_spike"
        return anomaly


class BaselineMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, baseline: Optional[Dict[str, object]] = None) -> None:
        super().__init__(app)
        self.monitor = BaselineMonitor(baseline)

    async def dispatch(self, request: Request, call_next):
        started = time.monotonic()
        client_ip = request.client.host if request.client else "unknown"
        response = await call_next(request)
        elapsed_ms = int((time.monotonic() - started) * 1000)
        anomaly = self.monitor.evaluate(
            client_ip,
            request.method,
            request.url.path,
            response.status_code,
        )
        response.headers["X-Security-Baseline-Status"] = anomaly or "normal"
        response.headers["X-Request-Latency-MS"] = str(elapsed_ms)

        if anomaly:
            logger.warning(
                "network_baseline_anomaly",
                extra={
                    "anomaly": anomaly,
                    "method": request.method,
                    "path": request.url.path,
                    "status_code": response.status_code,
                    "client_ip": client_ip,
                    "latency_ms": elapsed_ms,
                },
            )
        return response
