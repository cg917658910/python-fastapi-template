"""Response builders bound to the current request context."""

from __future__ import annotations

from typing import Any

from fastapi import Request

from app.common.request_context import get_request_id, get_trace_id
from app.common.response import ApiResponse, ResponseMeta


def build_success_response(*, module: str, data: Any = None, message: str = "ok") -> ApiResponse:
    """Build the unified success envelope."""

    return ApiResponse(
        code="OK",
        message=message,
        data=data,
        meta=ResponseMeta(
            request_id=get_request_id(),
            trace_id=get_trace_id(),
            module=module,
        ),
    )


def build_error_response(
    *,
    module: str,
    code: str,
    message: str,
    details: Any = None,
) -> ApiResponse:
    """Build the unified error envelope."""

    return ApiResponse(
        code=code,
        message=message,
        data={"details": details} if details is not None else None,
        meta=ResponseMeta(
            request_id=get_request_id(),
            trace_id=get_trace_id(),
            module=module,
        ),
    )


def module_from_request(request: Request) -> str:
    """Infer a logical module name from the current request path."""

    path = request.url.path.removeprefix("/").split("/")
    if len(path) >= 3:
        return ".".join(path[2:])
    if path:
        return ".".join(part for part in path if part)
    return "system"
