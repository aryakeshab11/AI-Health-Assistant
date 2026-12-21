from __future__ import annotations

from fastapi import HTTPException

from app.database import SessionLocal
from app.tx import TransactionError, managed_transaction


def create_license_record(**kwargs) -> str:
    session = SessionLocal()
    try:
        with managed_transaction(session) as tx_session:
            from app.models import License

            license = License(
                license_key=kwargs.get("license_key"),
                user_id=kwargs.get("user_id"),
                provider=kwargs.get("provider"),
                amount_usd=kwargs.get("amount_usd", 0.0),
                currency=kwargs.get("currency", "USD"),
                amount_local=kwargs.get("amount_local"),
                session_id=kwargs.get("session_id"),
                trial_expires_at=kwargs.get("trial_expires_at"),
                active=kwargs.get("active", True),
            )
            tx_session.add(license)
            tx_session.flush()
            return license.license_key
    except TransactionError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    finally:
        session.close()
#create_license_record = create_license_record
