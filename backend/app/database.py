from __future__ import annotations

import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent  # Points to backend/
DEFAULT_DB = f"sqlite:///{(BASE_DIR / 'dev.db').as_posix()}"
DATABASE_URL = os.getenv("DATABASE_URL", DEFAULT_DB)

#DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./backend/dev.db")
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def init_database() -> None:
    from app import models
    Base.metadata.create_all(bind=engine)


def get_database():
    database = SessionLocal()
    try:
        yield database
    finally:
        database.close()
