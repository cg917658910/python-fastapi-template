# ruff: noqa: E402
"""Shared pytest fixtures and test environment bootstrap."""

from __future__ import annotations

import os
from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient

os.environ.setdefault("APP_ENV", "test")
os.environ.setdefault("DATABASE_URL", "sqlite+pysqlite:///:memory:")
os.environ.setdefault("REDIS_ENABLED", "false")

from app.main import app


@pytest.fixture
def client() -> Generator[TestClient, None, None]:
    """Yield a FastAPI test client for integration tests."""

    with TestClient(app) as test_client:
        yield test_client
