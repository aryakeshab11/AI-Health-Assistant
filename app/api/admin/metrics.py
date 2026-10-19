# Admin metrics endpoints (FastAPI example)
# app/api/admin/metrics.py

from fastapi import APIRouter, Depends
from sqlalchemy import create_engine, text
import os

router = APIRouter(prefix='/admin')
DATABASE_URL = os.getenv('DATABASE_URL')
_engine = create_engine(DATABASE_URL) if DATABASE_URL else None

@router.get('/metrics/summary')
def metrics_summary():
    if _engine is None:
        return { 'error': 'DATABASE_URL not configured' }

    with _engine.connect() as conn:
        mrr = conn.execute(text("SELECT COUNT(*) as subs FROM subscriptions WHERE status='active' ")).fetchone()
        users = conn.execute(text("SELECT COUNT(DISTINCT user_id) as users FROM usage_events")).fetchone()
        tokens = conn.execute(text("SELECT COALESCE(SUM(tokens),0) as tokens FROM usage_events")).fetchone()

    return {
        'active_subscriptions': int(mrr[0]) if mrr else 0,
        'distinct_users_tracked': int(users[0]) if users else 0,
        'total_tokens': int(tokens[0]) if tokens else 0
    }
