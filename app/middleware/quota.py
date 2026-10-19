# Quota middleware / helper (FastAPI example)
# Place under app/middleware/quota.py and import into API routes where you call the LLM

from typing import Optional
from fastapi import Depends, HTTPException, status
from datetime import datetime, timedelta

# This is a lightweight in-process quota implementation.
# For production use, back this by Redis (INCR + EXPIRE) or a DB with row-level locking.

# Example quotas (configurable by plan)
PLAN_QUOTAS = {
    'free': {
        'daily_tokens': 2000,
        'daily_queries': 20,
    },
    'base': {
        'daily_tokens': 20000,
        'daily_queries': 200,
    },
    'pro': {
        'daily_tokens': 100000,
        'daily_queries': 2000,
    }
}

# In-memory store for demo only (resets on process restart)
_QUOTA_STORE = {}


def _quota_key(user_id: str, day: str):
    return f"quota:{user_id}:{day}"


def get_plan_for_user(user_id: str) -> str:
    # Placeholder: wire to DB to get user's plan or subscription
    # Default to 'free' if unknown
    return 'free'


def check_and_consume_quota(user_id: str, tokens: int = 0, queries: int = 1) -> bool:
    """Return True if the quota allows the usage and consume it; otherwise False.
    Note: This is a process-local implementation for demonstration; use Redis for a real lab.
    """
    plan = get_plan_for_user(user_id)
    quotas = PLAN_QUOTAS.get(plan, PLAN_QUOTAS['free'])
    today = datetime.utcnow().strftime('%Y-%m-%d')
    key = _quota_key(user_id, today)
    state = _QUOTA_STORE.get(key, {'tokens': 0, 'queries': 0})

    if state['tokens'] + tokens > quotas['daily_tokens'] or state['queries'] + queries > quotas['daily_queries']:
        return False

    state['tokens'] += tokens
    state['queries'] += queries
    _QUOTA_STORE[key] = state
    return True


def quota_dependency(user_id: Optional[str] = None):
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='Missing user id')
    allowed = check_and_consume_quota(user_id)
    if not allowed:
        raise HTTPException(status_code=status.HTTP_402_PAYMENT_REQUIRED, detail='Quota exceeded — please upgrade')
    return True
