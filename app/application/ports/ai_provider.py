"""Optional AI provider port for future extensions."""

from __future__ import annotations

from typing import Any, Protocol


class AiProvider(Protocol):
    """Contract for optional AI adapters.

    Concrete implementations belong in infrastructure and must not leak into
    core modules by default.
    """

    def healthcheck(self) -> bool:
        """Return whether the provider is currently available."""

    def generate_structured(self, *, prompt: str, schema: dict[str, Any]) -> dict[str, Any]:
        """Generate structured output that conforms to the supplied schema."""
