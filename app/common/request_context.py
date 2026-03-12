"""Request-scoped context variables for tracing and audit metadata."""

from __future__ import annotations

import contextvars
from dataclasses import dataclass

trace_id_ctx: contextvars.ContextVar[str] = contextvars.ContextVar("trace_id", default="-")
request_id_ctx: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")


@dataclass(frozen=True)
class RequestContextTokens:
    """Tokens used to safely reset request-scoped context after the response."""

    request_id_token: contextvars.Token[str]
    trace_id_token: contextvars.Token[str]


def bind_request_context(*, request_id: str, trace_id: str) -> RequestContextTokens:
    """Bind request-scoped identifiers into context variables."""

    return RequestContextTokens(
        request_id_token=request_id_ctx.set(request_id),
        trace_id_token=trace_id_ctx.set(trace_id),
    )


def reset_request_context(tokens: RequestContextTokens) -> None:
    """Reset the request-scoped context to its previous state."""

    request_id_ctx.reset(tokens.request_id_token)
    trace_id_ctx.reset(tokens.trace_id_token)


def get_request_id() -> str:
    """Return the current request identifier."""

    return request_id_ctx.get()


def get_trace_id() -> str:
    """Return the current trace identifier."""

    return trace_id_ctx.get()
