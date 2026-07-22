"""Workflow stage advancement event."""

from __future__ import annotations

from dataclasses import dataclass

from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.events import DomainEvent
from shared.domain.types import ProjectId


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkflowAdvanced(DomainEvent):
    """Raised when Project Brain advances in the workflow pipeline."""

    project_id: ProjectId
    from_stage: WorkflowStage
    to_stage: WorkflowStage
