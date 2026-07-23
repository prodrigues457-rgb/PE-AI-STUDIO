"""Alembic migration runner for Project Brain persistence."""

from __future__ import annotations

from pathlib import Path

from alembic import command
from alembic.config import Config

ALEMBIC_INI = Path(__file__).resolve().parents[1] / "alembic.ini"


def run_migrations(database_url: str) -> None:
    """Apply all Alembic revisions to the database at ``database_url``."""
    config = Config(str(ALEMBIC_INI))
    config.set_main_option("sqlalchemy.url", database_url)
    command.upgrade(config, "head")
