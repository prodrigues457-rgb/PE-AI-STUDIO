"""Shared SQL repository operations for Project Brain adapters."""

from __future__ import annotations

from sqlalchemy import delete, select
from sqlalchemy.orm import Session, sessionmaker

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.infrastructure.mappers.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.infrastructure.persistence.base import session_scope
from atlas.project_brain.infrastructure.persistence.models import ProjectBrainRow
from shared.domain.types import ProjectId


class SqlProjectBrainRepositoryBase:
    """Shared persistence logic for SQL-backed repository adapters."""

    def __init__(self, session_factory: sessionmaker[Session]) -> None:
        self._session_factory = session_factory

    def save(self, aggregate: ProjectBrain) -> None:
        row = ProjectBrainMapper.to_row(aggregate)
        with session_scope(self._session_factory) as session:
            session.merge(row)

    def get_by_id(self, project_id: ProjectId) -> ProjectBrain | None:
        with session_scope(self._session_factory) as session:
            row = session.get(ProjectBrainRow, str(project_id.value))
            if row is None:
                return None
            return ProjectBrainMapper.to_aggregate(row)

    def exists(self, project_id: ProjectId) -> bool:
        with session_scope(self._session_factory) as session:
            row = session.get(ProjectBrainRow, str(project_id.value))
            return row is not None

    def list(self) -> tuple[ProjectBrain, ...]:
        with session_scope(self._session_factory) as session:
            rows = session.scalars(select(ProjectBrainRow)).all()
            return tuple(ProjectBrainMapper.to_aggregate(row) for row in rows)

    def delete(self, project_id: ProjectId) -> None:
        with session_scope(self._session_factory) as session:
            session.execute(
                delete(ProjectBrainRow).where(ProjectBrainRow.id == str(project_id.value))
            )
