"""Advance workflow stage use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.advance_workflow_stage import (
    AdvanceWorkflowStageCommand,
)
from atlas.project_brain.application.dto.workflow_dto import WorkflowDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain


class AdvanceWorkflowStageUseCase:
    """Advances Project Brain workflow by exactly one stage."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: AdvanceWorkflowStageCommand) -> WorkflowDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        aggregate.advance_workflow_stage(occurred_at=command.occurred_at)
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        return ProjectBrainMapper.to_workflow_dto(aggregate.id, aggregate.workflow_state)
