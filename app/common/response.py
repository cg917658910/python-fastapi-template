"""Unified API response models."""

from __future__ import annotations

from datetime import UTC, datetime
from typing import Any

from pydantic import BaseModel, Field


class ResponseMeta(BaseModel):
    """Metadata attached to every public response."""

    request_id: str = Field(description="Request identifier for correlation and idempotency")
    trace_id: str = Field(description="Trace identifier for distributed observability")
    module: str = Field(description="Logical module name")
    timestamp: datetime = Field(
        default_factory=lambda: datetime.now(UTC),
        description="Response creation timestamp in UTC",
    )


class ApiResponse(BaseModel):
    """Unified response envelope returned by all HTTP endpoints."""

    code: str = Field(description="Business-level status code")
    message: str = Field(description="Human-readable response message")
    data: Any | None = Field(default=None, description="Response payload")
    meta: ResponseMeta
