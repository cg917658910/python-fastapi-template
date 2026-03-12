"""Redis client bootstrap and lightweight readiness checks."""

from __future__ import annotations

from functools import lru_cache

from redis import Redis
from redis.exceptions import RedisError

from app.config import get_settings


@lru_cache
def get_redis_client() -> Redis:
    """Create and cache the shared Redis client."""

    settings = get_settings()
    return Redis.from_url(settings.redis_url, decode_responses=True)


def check_redis_connection() -> bool:
    """Run a ping against Redis when cache support is enabled."""

    try:
        get_redis_client().ping()
    except RedisError:
        return False
    return True
