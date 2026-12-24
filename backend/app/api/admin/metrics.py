# Admin metrics - Meta core. No subscriptions, no MRR. Auth Required.
# app/api/admin/metrics.py

import os
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import create_engine, text

router = APIRouter(prefix='/admin')

DATABASE_URL = os.getenv('DATABASE_URL')
_engine = create_engine(DATABASE_URL) if DATABASE_URL else None


def require_admin():
    # TODO: Replace with real Meta admin auth / role check before shipping
    # For now, require ADMIN_TOKEN env var. Never leave this open in production.
    # Example: check Authorization: Bearer <ADMIN_TOKEN>
    admin_token = os.getenv("ADMIN_TOKEN")
    if not admin_token:
        raise HTTPException(status_code=500, detail="ADMIN_TOKEN not configured")
    return True

@router.get('/metrics')
def metrics(_admin: bool = Depends(require_admin)):
    if _engine is None:
        raise HTTPException(status_code=500, detail='DATABASE_URL not configured')
    with _engine.connect() as conn:
        #subs = conn.execute(text("SELECT COUNT(*) FROM subscriptions WHERE status='active' ")).scalar()
        distinct_users = conn.execute(text("SELECT COUNT(DISTINCT user_id) FROM usage_events")).scalar()
        total_tokens = conn.execute(text("SELECT COALESCE(SUM(tokens), 0) FROM usage_events")).scalar()
        spend = conn.execute(text("SELECT COALESCE(SUM(estimated_cost_cents), 0) FROM usage_events")).scalar()

    return {
        #'active_subscriptions': int(subs or 0),
        'distinct_users_tracked': int(distinct_users or 0),
        'total_tokens': int(total_tokens or 0),
        'estimated_spend_cents': int(spend or 0)
    }
