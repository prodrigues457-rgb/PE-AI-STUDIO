"""SQLite-backed Project Brain repository adapter."""

from __future__ import annotations

from pathlib import Path

from alembic import command
from alembic.config import Config
from sqlalchemy.engine import Engine

from atlas.project_brain.infrastructure.persistence.base import (
    DEFAULT_SQLITE_PATH,
    create_engine_from_url,
    create_session_factory,
    sqlite_database_url,
)
from atlas.project_brain.infrastructure.repositories._sql_base import SqlProjectBrainRepositoryBase

_ALEMBIC_INI = Path(__file__).resolve().parents[1] / "persistence" / "alembic.ini"


class SqliteProjectBrainRepository(SqlProjectBrainRepositoryBase):
    """Persists Project Brain aggregates in a SQLite database file."""

    def __init__(
        self,
        *,
        database_path: Path | str = DEFAULT_SQLITE_PATH,
        engine: Engine | None = None,
        run_migrations: bool = True,
    ) -> None:
        self._database_url = sqlite_database_url(database_path)
        resolved_engine = engine or create_engine_from_url(self._database_url)
        if run_migrations:
            self._run_migrations(resolved_engine.url.render_as_string(hide_password=False))
        super().__init__(create_session_factory(resolved_engine))

    @staticmethod
    def _run_migrations(database_url: str) -> None:
        config = Config(str(_ALEMBIC_INI))
        config.set_main_option("sqlalchemy.url", database_url)
        command.upgrade(config, "head")
