"""Complete task use case."""

from __future__ import annotations

from atlas.project_brain.application.commands.complete_task import CompleteTaskCommand
from atlas.project_brain.application.dto.task_dto import TaskDTO
from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.application.services.event_collector import EventCollector
from atlas.project_brain.application.services.project_brain_mapper import ProjectBrainMapper
from atlas.project_brain.application.use_cases._loader import load_project_brain
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from shared.domain.errors import InvariantViolationError


class CompleteTaskUseCase:
    """Marks a task as done on Project Brain."""

    def __init__(self, repository: ProjectBrainRepository) -> None:
        self._repository = repository

    def execute(self, command: CompleteTaskCommand) -> TaskDTO:
        aggregate = load_project_brain(self._repository, command.project_id)
        matching = [task for task in aggregate.tasks if task.id == command.task_id]
        if not matching:
            msg = f"Task {command.task_id} not found on Project Brain {command.project_id}"
            raise InvariantViolationError(msg)
        aggregate.update_task_status(command.task_id, TaskStatus.DONE)
        self._repository.save(aggregate)
        EventCollector.collect(aggregate)
        updated = next(task for task in aggregate.tasks if task.id == command.task_id)
        return ProjectBrainMapper.to_task_dto(aggregate.id, updated)
