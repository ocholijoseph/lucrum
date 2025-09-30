"""
Redis configuration for Celery task queue and session management
"""

import redis
from celery import Celery
import os
import logging

logger = logging.getLogger("lucrum.redis")

# Redis connection
redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")

try:
    redis_client = redis.from_url(redis_url, decode_responses=True)
    # Test connection
    redis_client.ping()
    logger.info("Redis connection established")
except Exception as e:
    logger.error(f"Failed to connect to Redis: {e}")
    redis_client = None

# Celery configuration for background tasks
celery_app = Celery(
    "lucrum",
    broker=redis_url,
    backend=redis_url,
    include=[
        "src.workers.statement_worker",
        "src.workers.export_worker"
    ]
)

# Celery configuration
celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    # Performance settings for financial processing
    worker_concurrency=4,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    # Task routing
    task_routes={
        "src.workers.statement_worker.generate_statements": {"queue": "statements"},
        "src.workers.export_worker.generate_export": {"queue": "exports"},
    },
    # Timeouts aligned with constitutional requirements
    task_soft_time_limit=600,  # 10 minutes
    task_time_limit=900,       # 15 minutes
)

def get_redis_client():
    """Get Redis client instance"""
    return redis_client

def health_check_redis() -> bool:
    """Check Redis connection health"""
    try:
        if redis_client:
            redis_client.ping()
            return True
    except Exception as e:
        logger.error(f"Redis health check failed: {e}")
    return False
