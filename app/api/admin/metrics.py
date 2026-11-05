# Admin metrics endpoints (FastAPI example)
# Keep these simple; production should use auth/role checks.

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import create_engine, text
import os

router = APIRouter(prefix='/admin')
DATABASE_URL = os.getenv('DATABASE_URL')
_engine = create_engine(DATABASE_URL) if DATABASE_URL else None

@router.get('/metrics')
def metrics():
    if _engine is None:
        raise HTTPException(status_code=500, detail='DATABASE_URL not configured')
    with _engine.connect() as conn:
        subs = conn.execute(text("SELECT COUNT(*) FROM subscriptions WHERE status='active' ")).scalar()
        distinct_users = conn.execute(text("SELECT COUNT(DISTINCT user_id) FROM usage_events")).scalar()
        total_tokens = conn.execute(text("SELECT COALESCE(SUM(tokens), 0) FROM usage_events")).scalar()
        spend = conn.execute(text("SELECT COALESCE(SUM(estimated_cost_cents), 0) FROM usage_events")).scalar()

    return {
        'active_subscriptions': int(subs or 0),
        'distinct_users_tracked': int(distinct_users or 0),
        'total_tokens': int(total_tokens or 0),
        'estimated_spend_cents': int(spend or 0)
    }
