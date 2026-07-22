"""Task entity owned by Project Brain."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.entity import Entity
from shared.domain.errors import DomainValidationError, InvariantViolationError
from shared.domain.types import ActorId, ConstraintId, DecisionId, TaskId

_ALLOWED_STATUS_TRANSITIONS: dict[TaskStatus, frozenset[TaskStatus]] = {
    TaskStatus.OPEN: frozenset({TaskStatus.IN_PROGRESS, TaskStatus.BLOCKED, TaskStatus.DONE}),
    TaskStatus.IN_PROGRESS: frozenset({TaskStatus.BLOCKED, TaskStatus.DONE, TaskStatus.OPEN}),
    TaskStatus.BLOCKED: frozenset({TaskStatus.OPEN, TaskStatus.IN_PROGRESS}),
    TaskStatus.DONE: frozenset(),
}


@dataclass(kw_only=True, slots=True, eq=False)
class Task(Entity[TaskId]):
    """Action item derived from a decision or constraint."""

    title: str
    assignee: ActorId
    workflow_stage: WorkflowStage
    status: TaskStatus
    linked_decision_id: DecisionId | None = None
    linked_constraint_id: ConstraintId | None = None
    blocked_by: tuple[TaskId, ...] = ()

    def __post_init__(self) -> None:
        normalized_title = self.title.strip()
        if not normalized_title:
            raise DomainValidationError("Task title cannot be empty")
        if normalized_title != self.title:
            object.__setattr__(self, "title", normalized_title)
        if self.linked_decision_id is None and self.linked_constraint_id is None:
            raise DomainValidationError("Task must link to a decision or a constraint")

    def transition_status(self, new_status: TaskStatus) -> None:
        allowed = _ALLOWED_STATUS_TRANSITIONS.get(self.status, frozenset())
        if new_status not in allowed:
            msg = f"Cannot transition task {self.id} from {self.status} to {new_status}"
            raise InvariantViolationError(msg)
        object.__setattr__(self, "status", new_status)
