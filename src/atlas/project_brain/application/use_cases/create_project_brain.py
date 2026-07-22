"""Create Project Brain use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.create_project_brain import CreateProjectBrainCommand
from atlas.project_brain.application.dto.project_brain_dto import ProjectBrainDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.value_objects.client_reference import ClientReference


class CreateProjectBrainUseCase:
    """Instantiates a Project Brain aggregate and persists it."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: CreateProjectBrainCommand) -> ProjectBrainDTO:
        client = ClientReference(
            name=command.client_name,
            external_reference=command.client_external_reference,
        )
        aggregate = ProjectBrain.create(
            project_name=command.project_name,
            client=client,
            created_by=command.created_by,
            description=command.description,
            budget=command.budget,
            schedule=command.schedule,
            event_context=command.event_context,
            project_id=command.project_id,
        )
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_project_brain_dto(aggregate)
