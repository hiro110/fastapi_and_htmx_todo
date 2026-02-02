from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from pathlib import Path
from typing import Generator

# Database configuration
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent
SQLALCHEMY_DATABASE_URL = f"sqlite:///{BASE_DIR}/todos.db"

# Create engine
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models (re-export for compatibility)
Base = declarative_base()


def get_db() -> Generator[Session, None, None]:
    """
    Database session dependency for FastAPI.

    Creates a new session for each request and ensures cleanup.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
