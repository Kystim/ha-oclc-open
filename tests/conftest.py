"""Shared fixtures."""

from __future__ import annotations

from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


def load_fixture(name: str) -> str:
    """Return a fixture file's content."""
    return (FIXTURES / name).read_text(encoding="utf-8")

