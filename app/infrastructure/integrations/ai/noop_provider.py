"""Noop AI adapter used until a real provider is wired in."""

from __future__ import annotations

from typing import Any

from app.application.ports.ai_provider import AiProvider


class NoopAiProvider(AiProvider):
    """Safe default adapter for projects that do not enable AI at startup."""

    def healthcheck(self) -> bool:
        return True

    def generate_structured(self, *, prompt: str, schema: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError(
            "No AI provider is configured. Add a concrete infrastructure adapter before use."
        )
