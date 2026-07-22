"""Tests for Task entity."""

from __future__ import annotations

import pytest

from atlas.project_brain.domain.entities.task import Task
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.errors import DomainValidationError, InvariantViolationError
from shared.domain.types import new_actor_id, new_constraint_id, new_decision_id, new_task_id


def test_task_requires_decision_or_constraint_link() -> None:
    with pytest.raises(DomainValidationError, match="decision or a constraint"):
        Task(
            id=new_task_id(),
            title="Review brief",
            assignee=new_actor_id(),
            workflow_stage=WorkflowStage.KNOWLEDGE,
            status=TaskStatus.OPEN,
        )


def test_task_normalizes_title() -> None:
    task = Task(
        id=new_task_id(),
        title="  Coordinate MEP  ",
        assignee=new_actor_id(),
        workflow_stage=WorkflowStage.PLANNING,
        status=TaskStatus.OPEN,
        linked_decision_id=new_decision_id(),
    )
    assert task.title == "Coordinate MEP"


def test_task_status_transition_rules() -> None:
    task = Task(
        id=new_task_id(),
        title="Draft plan",
        assignee=new_actor_id(),
        workflow_stage=WorkflowStage.ARCHITECTURE,
        status=TaskStatus.OPEN,
        linked_constraint_id=new_constraint_id(),
    )

    task.transition_status(TaskStatus.DONE)
    assert task.status is TaskStatus.DONE

    with pytest.raises(InvariantViolationError, match="Cannot transition"):
        task.transition_status(TaskStatus.OPEN)
