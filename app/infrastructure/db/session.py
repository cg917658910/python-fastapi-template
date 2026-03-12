"""SQLAlchemy engine and session management."""

from __future__ import annotations

from collections.abc import Generator
from functools import lru_cache

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from app.config.database import DatabaseConfig, get_database_config


@lru_cache
def get_engine() -> Engine:
    """Create the shared SQLAlchemy engine for the current runtime."""

    config = get_database_config()
    return create_engine(
        config.url,
        echo=config.echo,
        pool_pre_ping=config.pool_pre_ping,
        future=True,
    )


@lru_cache
def get_session_factory() -> sessionmaker[Session]:
    """Create the SQLAlchemy session factory used across the application."""

    return sessionmaker(
        bind=get_engine(),
        autoflush=False,
        autocommit=False,
        expire_on_commit=False,
        class_=Session,
    )


def get_db_session() -> Generator[Session, None, None]:
    """Yield a request-scoped database session."""

    session = get_session_factory()()
    try:
        yield session
    finally:
        session.close()


def check_database_connection(config: DatabaseConfig | None = None) -> bool:
    """Run a lightweight readiness check against the configured database."""

    try:
        engine = get_engine() if config is None else create_engine(
            config.url,
            echo=config.echo,
            pool_pre_ping=config.pool_pre_ping,
            future=True,
        )
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))
    except SQLAlchemyError:
        return False
    return True
