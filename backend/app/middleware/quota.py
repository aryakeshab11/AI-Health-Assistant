# Quota middleware - Meta core, sigle free tier, no billing, no plans
# Place under app/middleware/quota.py

from typing import Optional
from fastapi import HTTPException, status #Depends
from datetime import datetime, timezone

# Single tier for Meta users. 
# 2000 tokens / 20 queries per user per day
QUOTA = {
        "daily_tokens": 2000,
        "daily_queries": 20,
    # 'base': {
    #     'daily_tokens': 20000,
    #     'daily_queries': 200,
    # },
    # 'pro': {
    #     'daily_tokens': 100000,
    #     'daily_queries': 2000,
    # }
}

# In-memory store for demo/ single -instance. Reset on restart.
# For multi-instance prod, use redis_quota.py in docs/ as reference
_QUOTA_STORE = {}


def _quota_key(user_id: str, day: str) -> str:
    return f"quota:{user_id}:{day}"


# def get_plan_for_user(user_id: str) -> str:
#     # Placeholder: wire to DB to get user's plan or subscription
#     # Default to 'free' if unknown
#     return 'free'


def check_and_consume_quota(user_id: str, tokens: int = 0, queries: int = 1) -> bool:
    """
    Return True if the quota allows the usage and consume it; otherwise False. No billing.
    """
    # plan = get_plan_for_user(user_id)
    # quotas = PLAN_QUOTAS.get(plan, PLAN_QUOTAS['free'])
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    key = _quota_key(user_id, today)
    state = _QUOTA_STORE.get(key, {'tokens': 0, 'queries': 0})

    if state['tokens'] + tokens > QUOTA['daily_tokens']:
        return False
    if state["queries"] + queries > QUOTA["daily_queries"]:
        return False

    state['tokens'] += tokens
    state['queries'] += queries
    _QUOTA_STORE[key] = state
    return True


def quota_dependency(user_id: Optional[str] = None):
    if not user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing user id")
    allowed = check_and_consume_quota(user_id)
    if not allowed:
        # 429, NOT 402. No upgrades, no payment.
        raise HTTPException(status_code=status.HTTP_429_TOO_MANY_REQUESTS, detail="Quota exceeded — try again tomorrow")
    return True
