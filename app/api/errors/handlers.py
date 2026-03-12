"""Global exception handlers for the public HTTP API."""

from __future__ import annotations

import logging

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from app.api.dependencies.response_factory import build_error_response, module_from_request
from app.common.exceptions import AppError

logger = logging.getLogger("app.api.errors")


def register_exception_handlers(application: FastAPI) -> None:
    """Attach all framework-wide exception handlers."""

    @application.exception_handler(AppError)
    async def handle_application_error(request: Request, exc: AppError) -> JSONResponse:
        payload = build_error_response(
            module=module_from_request(request),
            code=exc.code,
            message=exc.message,
            details=exc.details,
        )
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump(mode="json"))

    @application.exception_handler(RequestValidationError)
    async def handle_request_validation(
        request: Request,
        exc: RequestValidationError,
    ) -> JSONResponse:
        payload = build_error_response(
            module=module_from_request(request),
            code="REQUEST_VALIDATION_ERROR",
            message="request validation failed",
            details=exc.errors(),
        )
        return JSONResponse(status_code=422, content=payload.model_dump(mode="json"))

    @application.exception_handler(Exception)
    async def handle_unexpected_error(request: Request, exc: Exception) -> JSONResponse:
        logger.exception(
            "unhandled_exception",
            extra={
                "module_name": module_from_request(request),
                "action": f"{request.method} {request.url.path}",
                "error_code": "INTERNAL_SERVER_ERROR",
            },
        )
        payload = build_error_response(
            module=module_from_request(request),
            code="INTERNAL_SERVER_ERROR",
            message="internal server error",
        )
        return JSONResponse(status_code=500, content=payload.model_dump(mode="json"))
