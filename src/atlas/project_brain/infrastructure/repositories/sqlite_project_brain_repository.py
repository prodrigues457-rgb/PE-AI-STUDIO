"""SQLite-backed Project Brain repository adapter."""

from __future__ import annotations

from pathlib import Path

from sqlalchemy.engine import Engine

from atlas.project_brain.infrastructure.persistence.base import (
    DEFAULT_SQLITE_PATH,
    create_engine_from_url,
    create_session_factory,
    sqlite_database_url,
)
from atlas.project_brain.infrastructure.persistence.migrations.runner import run_migrations
from atlas.project_brain.infrastructure.repositories._sql_base import SqlProjectBrainRepositoryBase


class SqliteProjectBrainRepository(SqlProjectBrainRepositoryBase):
    """Persists Project Brain aggregates in a SQLite database file."""

    def __init__(
        self,
        *,
        database_path: Path | str = DEFAULT_SQLITE_PATH,
        engine: Engine | None = None,
        run_migrations_on_init: bool = True,
    ) -> None:
        self._database_url = sqlite_database_url(database_path)
        resolved_engine = engine or create_engine_from_url(self._database_url)
        if run_migrations_on_init:
            run_migrations(resolved_engine.url.render_as_string(hide_password=False))
        super().__init__(create_session_factory(resolved_engine))
