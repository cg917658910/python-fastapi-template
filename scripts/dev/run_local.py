"""Run the FastAPI application locally."""

from __future__ import annotations

import uvicorn

from app.config import get_settings


def main() -> None:
    """Start the local development server."""

    settings = get_settings()
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=settings.app_env in {"local", "dev"},
    )


if __name__ == "__main__":
    main()
