"""Get Project Brain use case."""

from __future__ import annotations

from atlas.project_brain.application.dto.project_brain_dto import ProjectBrainDTO
from atlas.project_brain.application.queries.get_project_brain import GetProjectBrainByIdQuery
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository


class GetProjectBrainUseCase:
    """Loads a Project Brain aggregate and returns its read model."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, query: GetProjectBrainByIdQuery) -> ProjectBrainDTO:
        aggregate = load_project_brain(self._repository, query.project_id)
        return ProjectBrainMapper.to_project_brain_dto(aggregate)
