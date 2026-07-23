"""PostgreSQL-backed Project Brain repository adapter."""

from __future__ import annotations

import os

from sqlalchemy.engine import Engine

from atlas.project_brain.infrastructure.persistence.base import (
    create_engine_from_url,
    create_session_factory,
)
from atlas.project_brain.infrastructure.persistence.migrations.runner import run_migrations
from atlas.project_brain.infrastructure.repositories._sql_base import SqlProjectBrainRepositoryBase


class PostgresProjectBrainRepository(SqlProjectBrainRepositoryBase):
    """Persists Project Brain aggregates in PostgreSQL."""

    def __init__(
        self,
        *,
        database_url: str | None = None,
        engine: Engine | None = None,
        run_migrations_on_init: bool = True,
    ) -> None:
        resolved_url = database_url or os.environ.get("DATABASE_URL")
        if not resolved_url:
            msg = "DATABASE_URL is required for PostgresProjectBrainRepository"
            raise ValueError(msg)
        self._database_url = resolved_url
        resolved_engine = engine or create_engine_from_url(resolved_url)
        if run_migrations_on_init:
            run_migrations(resolved_engine.url.render_as_string(hide_password=False))
        super().__init__(create_session_factory(resolved_engine))
