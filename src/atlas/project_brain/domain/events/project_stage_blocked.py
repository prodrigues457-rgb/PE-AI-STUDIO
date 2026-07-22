"""Workflow stage blocked event."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.events import DomainEvent
from shared.domain.types import ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectStageBlocked(DomainEvent):
    """Raised when a workflow transition is rejected."""

    project_id: ProjectId
    from_stage: WorkflowStage
    attempted_stage: WorkflowStage
    reason: str
