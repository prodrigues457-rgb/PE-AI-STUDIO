"""Mandatory workflow pipeline stages."""

from __future__ import annotations

from enum import StrEnum


class WorkflowStage(StrEnum):
    """Fixed forward-only workflow pipeline stages."""

    KNOWLEDGE = "knowledge"
    UNDERSTANDING = "understanding"
    PLANNING = "planning"
    ARCHITECTURE = "architecture"
    PARAMETRIC_STRATEGY = "parametric_strategy"
    GEOMETRY = "geometry"
    DOCUMENTATION = "documentation"
    PRESENTATION = "presentation"

    def next_stage(self) -> WorkflowStage | None:
        order = _WORKFLOW_ORDER
        index = order.index(self)
        if index + 1 >= len(order):
            return None
        return order[index + 1]

    def comes_before(self, other: WorkflowStage) -> bool:
        return _WORKFLOW_ORDER.index(self) < _WORKFLOW_ORDER.index(other)

    def comes_at_or_after(self, other: WorkflowStage) -> bool:
        return _WORKFLOW_ORDER.index(self) >= _WORKFLOW_ORDER.index(other)


_WORKFLOW_ORDER: tuple[WorkflowStage, ...] = (
    WorkflowStage.KNOWLEDGE,
    WorkflowStage.UNDERSTANDING,
    WorkflowStage.PLANNING,
    WorkflowStage.ARCHITECTURE,
    WorkflowStage.PARAMETRIC_STRATEGY,
    WorkflowStage.GEOMETRY,
    WorkflowStage.DOCUMENTATION,
    WorkflowStage.PRESENTATION,
)
