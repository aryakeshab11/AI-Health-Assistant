from __future__ import annotations

import hashlib
import hmac
import os
import secrets
import smtplib
import uuid
from datetime import datetime, timedelta, timezone
from email.message import EmailMessage

from fastapi import APIRouter, Depends, HTTPException, status
import jwt
#from jwt.exceptions import InvalidTokenError
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.database import get_database
from app.models import EmailLoginCode, User

router = APIRouter(prefix="/auth", tags=["authentication"])
CODE_TTL_MINUTES = 10
CODE_RESEND_SECONDS = 60
MAX_CODE_ATTEMPTS = 5
TOKEN_TTL_MINUTES = 60 * 24


class CodeRequest(BaseModel):
    email: str = Field(min_length=3, max_length=254)


class CodeVerify(BaseModel):
    email: str = Field(min_length=3, max_length=254)
    code: str = Field(pattern=r"^\d{9}$")


def _normalize_email(value: str) -> str:
    email = value.strip().lower()
    if email.count("@") != 1 or any(ch.isspace() for ch in email):
        raise HTTPException(status_code=422, detail="Enter a valid email address.")
    local, domain = email.rsplit("@", 1)
    if not local or "." not in domain or domain.startswith(".") or domain.endswith("."):
        raise HTTPException(status_code=422, detail="Enter a valid email address.")
    return email


def _secret() -> str:
    value = os.getenv("AUTH_SECRET_KEY", "")
    if len(value) < 32 or value.startswith("replace-"):
        raise HTTPException(status_code=503, detail="Authentication is not configured securely.")
    return value


def _code_digest(email: str, code: str) -> str:
    return hmac.new(_secret().encode(), f"{email}:{code}".encode(), hashlib.sha256).hexdigest()


def _send_code(email: str, code: str) -> None:
    host = os.getenv("SMTP_HOST", "127.0.0.1")
    port = int(os.getenv("SMTP_PORT", "1025"))
    sender = os.getenv("SMTP_FROM", "AI Health Assistant <noreply@localhost>")
    message = EmailMessage()
    message["Subject"] = "Your AI Health Assistant sign-in code"
    message["From"] = sender
    message["To"] = email
    message.set_content(
        f"Your verification code is {code}. It expires in {CODE_TTL_MINUTES} minutes. "
        "If you did not request this code, you can ignore this email."
    )
    with smtplib.SMTP(host, port, timeout=10) as smtp:
        if os.getenv("SMTP_STARTTLS", "false").lower() == "true":
            smtp.starttls()
        username = os.getenv("SMTP_USERNAME")
        password = os.getenv("SMTP_PASSWORD")
        if username and password:
            smtp.login(username, password)
        smtp.send_message(message)


@router.post("/request-code", status_code=status.HTTP_202_ACCEPTED)
def request_code(payload: CodeRequest, database: Session = Depends(get_database)) -> dict[str, str]:
    email = _normalize_email(payload.email)
    now = datetime.utcnow()
    previous = database.query(EmailLoginCode).filter(EmailLoginCode.email == email).first()
    if previous and previous.created_at > now - timedelta(seconds=CODE_RESEND_SECONDS):
        # Avoid disclosing whether an account exists; also throttle repeated requests.
        return {"message": "If the address can receive email, a sign-in code has been sent."}

    code = f"{secrets.randbelow(1_000_000_000):09d}"
    if previous:
        database.delete(previous)
        database.flush()
    database.add(EmailLoginCode(
        email=email,
        code_digest=_code_digest(email, code),
        created_at=now,
        expires_at=now + timedelta(minutes=CODE_TTL_MINUTES),
        attempts=0,
    ))
    database.commit()
    try:
        _send_code(email, code)
    except (OSError, smtplib.SMTPException, ValueError) as exc:
        database.query(EmailLoginCode).filter(EmailLoginCode.email == email).delete()
        database.commit()
        # Do not log recipient, code, SMTP credentials, or raw provider response.
        print(f"OTP email delivery failed ({type(exc).__name__}).")
        raise HTTPException(status_code=503, detail="Email delivery is temporarily unavailable.") from exc
    return {"message": "If the address can receive email, a sign-in code has been sent."}


@router.post("/verify-code")
def verify_code(payload: CodeVerify, database: Session = Depends(get_db)) -> dict[str, str | int]:
    email = _normalize_email(payload.email)
    now = datetime.utcnow()
    entry = database.query(EmailLoginCode).filter(EmailLoginCode.email == email).first()
    if not entry or entry.expires_at <= now or entry.attempts >= MAX_CODE_ATTEMPTS:
        if entry:
            database.delete(entry)
            database.commit()
        raise HTTPException(status_code=401, detail="Invalid or expired verification code.")

    expected = entry.code_digest
    actual = _code_digest(email, payload.code)
    if not hmac.compare_digest(expected, actual):
        entry.attempts += 1
        if entry.attempts >= MAX_CODE_ATTEMPTS:
            database.delete(entry)
        database.commit()
        raise HTTPException(status_code=401, detail="Invalid or expired verification code.")

    database.delete(entry)
    user = database.query(User).filter(User.email == email).first()
    if user is None:
        user = User(id=str(uuid.uuid4()), email=email, created_at=now)
        database.add(user)
    database.commit()
    jwt_now = datetime.now(timezone.utc)
    jwt_expires = jwt_now + timedelta(minutes=TOKEN_TTL_MINUTES)
    token = jwt.encode(
        {
            "sub": user.id,
            "email": user.email,
            "iss": "ai-health-assistant",
            "aud": "ai-health-assistant-api",
            "iat": jwt_now,
            "exp": jwt_expires
        },
        _secret(),
        algorithm="HS256",
    )
    return {"access_token": token, "token_type": "bearer", "expires_in": TOKEN_TTL_MINUTES * 60}
