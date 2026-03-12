"""Run the standard quality gates for the template."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]


def run_command(command: list[str]) -> None:
    """Run one quality command and fail fast if it exits non-zero."""

    subprocess.run(command, cwd=PROJECT_ROOT, check=True)


def main() -> None:
    """Execute linting, typing, and tests in the expected order."""

    commands = [
        [sys.executable, "-m", "ruff", "check", "."],
        [sys.executable, "-m", "mypy", "app", "tests"],
        [sys.executable, "-m", "pytest"],
    ]

    for command in commands:
        run_command(command)


if __name__ == "__main__":
    main()
