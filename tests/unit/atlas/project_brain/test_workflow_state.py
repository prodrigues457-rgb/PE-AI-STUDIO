"""Tests for WorkflowState value object."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from atlas.project_brain.domain.value_objects.workflow_state import WorkflowState
from shared.domain.errors import InvariantViolationError


def test_workflow_state_starts_at_knowledge() -> None:
    state = WorkflowState()
    assert state.current_stage is WorkflowStage.KNOWLEDGE
    assert state.history == ()


def test_workflow_state_advances_one_stage() -> None:
    occurred_at = datetime(2026, 7, 22, 12, 0, tzinfo=UTC)
    state = WorkflowState()
    advanced = state.advance(occurred_at=occurred_at)

    assert advanced.current_stage is WorkflowStage.UNDERSTANDING
    assert len(advanced.history) == 1
    transition = advanced.history[0]
    assert transition.from_stage is WorkflowStage.KNOWLEDGE
    assert transition.to_stage is WorkflowStage.UNDERSTANDING
    assert transition.occurred_at == occurred_at


def test_workflow_state_cannot_advance_past_presentation() -> None:
    state = WorkflowState(current_stage=WorkflowStage.PRESENTATION)
    with pytest.raises(InvariantViolationError, match="final stage"):
        state.advance(occurred_at=datetime(2026, 7, 22, tzinfo=UTC))
