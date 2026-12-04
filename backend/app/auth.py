from __future__ import annotations

import os
from typing import Any, Dict, Optional

from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jose import JWTError, jwt

security = HTTPBearer(auto_error=False)


def require_api_auth(
    auth: Optional[HTTPAuthorizationCredentials] = Depends(security),
) -> Dict[str, Any]:
    """Validate a bearer JWT. AUTH_DISABLED is a local-development-only escape hatch."""
    if os.getenv("AUTH_DISABLED", "false").strip().lower() == "true":
        return {"sub": "local-dev-user"}

    if auth is None or not auth.credentials:
        raise HTTPException(status_code=401, detail="Authentication required.")

    issuer = os.getenv("AUTH_ISSUER")
    audience = os.getenv("AUTH_AUDIENCE")
    public_key = os.getenv("AUTH_PUBLIC_KEY")
    if not issuer or not audience or not public_key:
        raise HTTPException(status_code=503, detail="Authentication is not configured.")

    try:
        return jwt.decode(
            auth.credentials,
            public_key,
            algorithms=["RS256"],
            audience=audience,
            issuer=issuer,
        )
    except JWTError as exc:
        raise HTTPException(status_code=401, detail="Invalid or expired bearer token.") from exc
