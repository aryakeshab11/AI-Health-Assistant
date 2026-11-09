from __future__ import annotations

import os
from typing import Any

from fastapi import HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

security = HTTPBearer(auto_error=False)


def _is_dev_bypass() -> bool:
    return os.getenv("AUTH_DISABLED", "false").strip().lower() == "true"


def _decode_token(token: str) -> dict[str, Any]:
    issuer = os.getenv("AUTH_ISSUER")
    audience = os.getenv("AUTH_AUDIENCE")
    public_key = os.getenv("AUTH_PUBLIC_KEY")

    if _is_dev_bypass():
        return {"sub": "local-dev-user"}

    if not public_key:
        raise HTTPException(
            status_code=401,
            detail="Authentication is configured but no verification key is available.",
        )

    try:
        return jwt.decode(
            token,
            public_key,
            algorithms=["RS256"],
            audience=audience,
            issuer=issuer,
        )
    except JWTError as exc:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired bearer token.",
        ) from exc


def require_api_auth(
    auth: HTTPAuthorizationCredentials | None = None,
) -> bool:
    if _is_dev_bypass():
        return True

    if auth is None or not auth.credentials:
        raise HTTPException(status_code=401, detail="Authentication required.")

    token = auth.credentials.strip()
    if not token:
        raise HTTPException(status_code=401, detail="Authentication required.")

    _decode_token(token)
    return True
