"""Database session dependency for request handlers."""

from __future__ import annotations

from collections.abc import Generator

from sqlalchemy.orm import Session

from app.infrastructure.db.session import get_db_session


def db_session_dependency() -> Generator[Session, None, None]:
    """Expose one SQLAlchemy session per request."""

    yield from get_db_session()
