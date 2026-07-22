"""Workflow facet stored on Project Brain."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.errors import InvariantViolationError
from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkflowStageTransition(ValueObject):
    """Single forward workflow transition."""

    from_stage: WorkflowStage
    to_stage: WorkflowStage
    occurred_at: datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkflowState(ValueObject):
    """Current workflow stage and immutable transition history."""

    current_stage: WorkflowStage = WorkflowStage.KNOWLEDGE
    history: tuple[WorkflowStageTransition, ...] = ()

    def advance(self, *, occurred_at: datetime) -> WorkflowState:
        next_stage = self.current_stage.next_stage()
        if next_stage is None:
            msg = f"Workflow is already at final stage {self.current_stage}"
            raise InvariantViolationError(msg)
        transition = WorkflowStageTransition(
            from_stage=self.current_stage,
            to_stage=next_stage,
            occurred_at=occurred_at,
        )
        return WorkflowState(
            current_stage=next_stage,
            history=(*self.history, transition),
        )
