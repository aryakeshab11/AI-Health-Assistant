from __future__ import annotations

import os
from typing import Any

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
import jwt
from jwt.exceptions import InvalidTokenError
security = HTTPBearer(auto_error=False)


def require_api_auth(
    auth: HTTPAuthorizationCredentials | None = Depends(security),
) -> dict[str, Any]:
    
    # App-issued passwordless sessions. Never bypass this in deployed environments.
    if (
        os.getenv("AUTH_DISABLED", "false").strip().lower() == "true"
        and os.getenv("APP_ENV", "development") == "development"
    ):
        return {"sub": "local-dev-user", "email": "local@example.test"}

    if auth is None or not auth.credentials:
        raise HTTPException(status_code=401, detail="Authentication required.")
    
    secret = os.getenv("AUTH_SECRET_KEY", "")
    if len(secret) >= 32 and not secret.startswith("replace-"):
        try:
            return jwt.decode(
                auth.credentials,
                secret,
                algorithms=["HS256"],
                audience="ai-health-assistant-api",
                issuer="ai-health-assistant",
            )
        except InvalidTokenError:
            pass

    # Keep support for externally-issued RS256 tokens during migration.
    issuer = os.getenv("AUTH_ISSUER")
    audience = os.getenv("AUTH_AUDIENCE")
    public_key = os.getenv("AUTH_PUBLIC_KEY")
    if issuer and audience and public_key:
        try:
            return jwt.decode(
                auth.credentials,
                public_key,
                algorithms=["RS256"],
                audience=audience,
                issuer=issuer)
        except InvalidTokenError:
            pass
    if not secret and not (issuer and audience and public_key):
        raise HTTPException(status_code=503, detail="Authentication is not configured.")
    raise HTTPException(status_code=401, detail="Invalid or expired bearer token.")
