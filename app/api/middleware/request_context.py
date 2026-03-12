"""Request-scoped context middleware for traceability and structured logging."""

from __future__ import annotations

import logging
import time
import uuid
from collections.abc import Awaitable, Callable

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response

from app.common.request_context import bind_request_context, reset_request_context

logger = logging.getLogger("app.http.request")


class RequestContextMiddleware(BaseHTTPMiddleware):
    """Populate request and trace identifiers for the current request lifecycle."""

    async def dispatch(
        self,
        request: Request,
        call_next: Callable[[Request], Awaitable[Response]],
    ) -> Response:
        trace_id = request.headers.get("X-Trace-Id", str(uuid.uuid4()))
        request_id = request.headers.get("X-Request-Id", str(uuid.uuid4()))
        tokens = bind_request_context(request_id=request_id, trace_id=trace_id)

        start = time.perf_counter()
        try:
            response = await call_next(request)
        finally:
            elapsed_ms = int((time.perf_counter() - start) * 1000)
            logger.info(
                "request_completed",
                extra={
                    "module_name": "http",
                    "action": f"{request.method} {request.url.path}",
                    "elapsed_ms": elapsed_ms,
                },
            )
            reset_request_context(tokens)

        response.headers["X-Trace-Id"] = trace_id
        response.headers["X-Request-Id"] = request_id
        return response
