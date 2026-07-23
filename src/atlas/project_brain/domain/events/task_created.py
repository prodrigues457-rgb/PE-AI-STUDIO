"""Task creation event."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.events import DomainEvent
from shared.domain.types import ActorId, ProjectId, TaskId


@dataclass(frozen=True, slots=True, kw_only=True)
class TaskCreated(DomainEvent):
    """Raised when a task is added to Project Brain."""

    project_id: ProjectId
    task_id: TaskId
    assignee: ActorId
    workflow_stage: WorkflowStage
    status: TaskStatus
