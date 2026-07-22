"""Add constraint use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.add_constraint import AddConstraintCommand
from atlas.project_brain.application.dto.constraint_dto import ConstraintDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain


class AddConstraintUseCase:
    """Appends a constraint to Project Brain."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: AddConstraintCommand) -> ConstraintDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        source_references = tuple(reference.to_domain() for reference in command.source_references)
        constraint = aggregate.add_constraint(
            description=command.description,
            category=command.category,
            severity=command.severity,
            source_references=source_references,
            recorded_by=command.recorded_by,
            recorded_at=command.recorded_at,
            constraint_id=command.constraint_id,
        )
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_constraint_dto(aggregate.id, constraint)
