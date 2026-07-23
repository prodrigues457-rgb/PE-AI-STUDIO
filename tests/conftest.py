"""Shared pytest fixtures for Sprint 0."""

from __future__ import annotations

import sys
from collections.abc import Generator
from pathlib import Path

# Prepend src/ before stdlib so bounded-context packages resolve from src/.
_SRC = Path(__file__).resolve().parents[1] / "src"
if str(_SRC) not in sys.path:
    sys.path.insert(0, str(_SRC))


# SQLAlchemy requires the stdlib `platform` module during import. Preload it, then
# restore the PE AI Studio `src/platform/` package for application imports.
def _bootstrap_sqlalchemy_compat() -> None:
    import importlib

    src = str(_SRC)
    removed = src in sys.path
    if removed:
        sys.path.remove(src)
    if "platform" in sys.modules:
        del sys.modules["platform"]
    import platform as stdlib_platform  # noqa: F401, PLC0415

    import sqlalchemy  # noqa: F401, PLC0415

    if removed:
        sys.path.insert(0, src)
    del sys.modules["platform"]
    pe_platform = importlib.import_module("platform")
    sys.modules["platform"] = pe_platform
    # SQLAlchemy retains its stdlib reference; tests use the PE platform package.
    _ = stdlib_platform, sqlalchemy


_bootstrap_sqlalchemy_compat()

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
