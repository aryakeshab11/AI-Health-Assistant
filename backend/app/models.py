from datetime import datetime, timezone
from sqlalchemy import Boolean, Column, DateTime, Float, Integer, String

from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(128), unique=True, index=True, nullable=False)
    created_at = Column(DateTime, default=lambda:
                        datetime.now(timezone.utc))
    
class UsageEvent(Base):
    __tablename__ = "usage_events"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String(128), nullable=False, index=True)
    event_type = Column(String(64), nullable=True)
    model = Column(String(64), nullable=True)
    tokens = Column(Integer, nullable=True)
    estimated_cost_cents = Column(Integer, nullable=True)
    created_at = Column(DateTime, default=lambda:
                        datetime.now(timezone.utc))
    
