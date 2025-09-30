"""
Database configuration and connection management
ACID compliance and audit logging for financial data
"""

from sqlalchemy import create_engine, event
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import QueuePool
import os
import logging
from typing import Generator

# Database configuration
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://lucrum_user:lucrum_password@localhost:5432/lucrum_db"
)

# Engine configuration with ACID compliance
engine = create_engine(
    DATABASE_URL,
    poolclass=QueuePool,
    pool_size=20,
    max_overflow=30,
    pool_pre_ping=True,
    pool_recycle=3600,
    echo=os.getenv("DEBUG", "False").lower() == "true",
    # ACID compliance settings
    isolation_level="READ_COMMITTED",
    connect_args={
        "options": "-csearch_path=lucrum,public",
        "application_name": "lucrum_financial_generator",
    }
)

# Session configuration
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
    expire_on_commit=False
)

# Base class for ORM models
Base = declarative_base()

# Audit logging setup
logger = logging.getLogger("lucrum.database")

@event.listens_for(engine, "before_cursor_execute")
def receive_before_cursor_execute(conn, cursor, statement, parameters, context, executemany):
    """Log database queries for audit trail"""
    if not statement.strip().upper().startswith('SELECT'):
        logger.info(f"Database operation: {statement[:100]}...")

def get_db() -> Generator[Session, None, None]:
    """
    Dependency to get database session
    Ensures proper transaction handling
    """
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

def init_db():
    """Initialize database and create all tables"""
    Base.metadata.create_all(bind=engine)
    logger.info("Database initialized successfully")

def close_db():
    """Close database connections"""
    engine.dispose()
    logger.info("Database connections closed")
