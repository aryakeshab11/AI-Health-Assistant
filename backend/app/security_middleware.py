from __future__ import annotations

import os

from fastapi import FastAPI

from app.network_baseline import BaselineMiddleware


def configure_app_security(app: FastAPI) -> None:
    app.add_middleware(BaselineMiddleware)

    @app.middleware("http")
    async def security_headers(request, call_next):
        response = await call_next(request)
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["X-Powered-By"] = "AI-Health-Assistant"
        if os.getenv("APP_ENV", "development") == "production":
            response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        return response
