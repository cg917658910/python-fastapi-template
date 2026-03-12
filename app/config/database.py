"""Typed database configuration helpers."""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

from app.config import get_settings


@dataclass(frozen=True)
class DatabaseConfig:
    """Database runtime configuration consumed by SQLAlchemy bootstrap."""

    url: str
    echo: bool
    pool_pre_ping: bool = True


@lru_cache
def get_database_config() -> DatabaseConfig:
    """Build the typed database configuration from application settings."""

    settings = get_settings()
    return DatabaseConfig(url=settings.database_url, echo=settings.database_echo)
