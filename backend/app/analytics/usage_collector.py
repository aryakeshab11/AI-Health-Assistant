# Simple usage collector utilities
# app/analytics/usage_collector.py

import os
from datetime import datetime
from typing import Optional
from sqlalchemy import create_engine, text

DATABASE_URL = os.getenv('DATABASE_URL')

# Minimal helper — integrate with your app's DB layer (SQLAlchemy session) instead of raw SQL in prod.
_engine = create_engine(DATABASE_URL) if DATABASE_URL else None


def record_usage(user_id: str, event_type: str, model: Optional[str]=None, tokens: Optional[int]=None, estimated_cost_cents: Optional[int]=None, metadata: Optional[dict]=None):
    """Record a usage event to the usage_events table. This is used for showing cost and quota dashboards."""
    if _engine is None:
        # In local dev or test, fallback to logging
        print(f"USAGE: user={user_id} event={event_type} model={model} tokens={tokens} cost_cents={estimated_cost_cents}")
        return

    sql = text(
        "INSERT INTO usage_events (user_id, event_type, model, tokens, estimated_cost_cents, metadata, created_at) "
        "VALUES (:user_id, :event_type, :model, :tokens, :cost, :metadata, :now)"
    )
    with _engine.connect() as conn:
        conn.execute(sql, {
            'user_id': user_id,
            'event_type': event_type,
            'model': model,
            'tokens': tokens,
            'cost': estimated_cost_cents,
            'metadata': metadata,
            'now': datetime.utcnow()
        })

