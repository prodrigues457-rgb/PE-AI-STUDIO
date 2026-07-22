"""Shared pytest fixtures for Sprint 0."""

from __future__ import annotations

import sys
from collections.abc import Generator
from pathlib import Path

# Prepend src/ before stdlib so `platform` resolves to PE AI Studio package.
_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))

# Python stdlib exposes a top-level `platform` module that shadows src/platform/.
_platform = sys.modules.get("platform")
if _platform is not None:
    module_file = getattr(_platform, "__file__", None)
    if module_file is not None and "src/platform" not in module_file.replace("\\", "/"):
        del sys.modules["platform"]

import pytest

from shared.di import Container
from shared.infrastructure.logging import configure_logging


@pytest.fixture(autouse=True)
def _configure_test_logging() -> None:
    configure_logging("DEBUG")


@pytest.fixture
def container() -> Generator[Container, None, None]:
    """Provide a fresh DI container for each test."""
    di = Container()
    yield di
    di.clear()
