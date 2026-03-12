"""Health check endpoints for liveness and readiness."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.api.dependencies.response_factory import build_success_response
from app.common.response import ApiResponse
from app.config import get_settings
from app.infrastructure.cache.redis_client import check_redis_connection
from app.infrastructure.db.session import check_database_connection

router = APIRouter(prefix="/system/health", tags=["system"])


class ComponentHealth(BaseModel):
    """Per-component health state exposed by readiness checks."""

    status: Literal["up", "down", "disabled"] = Field(description="Component health status")


class HealthPayload(BaseModel):
    """Health response body used by live and ready endpoints."""

    status: Literal["ok", "ready", "degraded"] = Field(description="Overall health status")
    checks: dict[str, ComponentHealth] = Field(default_factory=dict, description="Component checks")


@router.get("/live", response_model=ApiResponse)
def live() -> ApiResponse:
    """Return a liveness response without touching external dependencies."""

    payload = HealthPayload(status="ok", checks={"service": ComponentHealth(status="up")})
    return build_success_response(module="system.health", data=payload.model_dump(mode="json"))


@router.get("/ready", response_model=ApiResponse)
def ready() -> ApiResponse:
    """Return readiness state for core infrastructure dependencies."""

    settings = get_settings()
    database_ok = check_database_connection()

    checks: dict[str, ComponentHealth] = {
        "database": ComponentHealth(status="up" if database_ok else "down"),
    }

    if settings.redis_enabled:
        redis_ok = check_redis_connection()
        checks["redis"] = ComponentHealth(status="up" if redis_ok else "down")
    else:
        checks["redis"] = ComponentHealth(status="disabled")

    overall: Literal["ready", "degraded"]
    if all(item.status in {"up", "disabled"} for item in checks.values()):
        overall = "ready"
    else:
        overall = "degraded"

    payload = HealthPayload(status=overall, checks=checks)
    return build_success_response(module="system.health", data=payload.model_dump(mode="json"))
