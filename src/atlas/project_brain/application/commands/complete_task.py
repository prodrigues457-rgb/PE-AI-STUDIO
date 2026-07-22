"""Complete task command."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.types import ProjectId, TaskId


@dataclass(frozen=True, slots=True, kw_only=True)
class CompleteTaskCommand:
    """Payload to mark a task as done."""

    project_id: ProjectId
    task_id: TaskId
