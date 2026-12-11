from __future__ import annotations

from collections.abc import Iterator
from contextlib import contextmanager

from sqlalchemy.exc import SQLAlchemyError


class TransactionError(RuntimeError):
    """Raised when a database transaction fails and is rolled back."""


@contextmanager
def managed_transaction(session) -> Iterator[object]:
    try:
        yield session
        session.commit()
    except SQLAlchemyError as exc:
        session.rollback()
        raise TransactionError(f"Database transaction failed: {exc}") from exc
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
