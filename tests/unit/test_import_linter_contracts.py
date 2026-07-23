"""Verify import-linter configuration is present."""

from __future__ import annotations

from pathlib import Path


def test_importlinter_configured_in_pyproject() -> None:
    pyproject = Path("pyproject.toml").read_text(encoding="utf-8")
    assert "[tool.importlinter]" in pyproject
    assert "Bounded contexts must not import ai_gateway" in pyproject
    assert "[[tool.importlinter.contracts]]" in pyproject
