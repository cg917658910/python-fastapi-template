"""Global exception handler registration."""

from app.api.errors.handlers import register_exception_handlers

__all__ = ["register_exception_handlers"]
