# Redis-backed quota enforcement example
# This uses atomic Redis commands: INCR and EXPIRE per user/day.
# For production, this avoids the in-memory quota state that resets on app restarts.

import os
from datetime import datetime
from typing import Dict, Optional

import redis

REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
r = redis.Redis.from_url(REDIS_URL, decode_responses=True)

PLAN_QUOTAS = {
    'free': {'daily_tokens': 2000, 'daily_queries': 20},
    'base': {'daily_tokens': 20000, 'daily_queries': 200},
    'pro': {'daily_tokens': 100000, 'daily_queries': 2000},
}


def _quota_key(user_id: str):
    today = datetime.utcnow().strftime('%Y-%m-%d')
    return f"quota:{user_id}:{today}"


def _consume_quota(user_id: str, tokens: int = 0, queries: int = 1, plan: str = 'free') -> bool:
    """Atomically check and update quota in Redis.
    Returns True when allowed and increments the counters; False when exceeded.
    """
    quota = PLAN_QUOTAS.get(plan, PLAN_QUOTAS['free'])
    key = _quota_key(user_id)
    pipe = r.pipeline(transaction=True)
    pipe.hincrby(key, 'tokens', tokens)
    pipe.hincrby(key, 'queries', queries)
    pipe.expire(key, 86400)
    result = pipe.execute()

    current_tokens = int(r.hget(key, 'tokens') or 0)
    current_queries = int(r.hget(key, 'queries') or 0)

    if current_tokens > quota['daily_tokens'] or current_queries > quota['daily_queries']:
        # Revert to previous state when over limit to keep consistency
        # This is a minimal pattern; production systems may want a Lua script for strict atomicity.
        r.hset(key, 'tokens', max(0, current_tokens - tokens))
        r.hset(key, 'queries', max(0, current_queries - queries))
        return False

    return True


# Example use:
# if not _consume_quota(user_id='u123', tokens=1200, queries=2, plan='free'):
#     raise HTTPException(status_code=402, detail='Quota exceeded — please upgrade.')
