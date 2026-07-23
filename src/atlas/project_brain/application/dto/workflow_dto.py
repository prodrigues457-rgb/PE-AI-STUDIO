"""Workflow DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkflowStageTransitionDTO:
    from_stage: str
    to_stage: str
    occurred_at: datetime


@dataclass(frozen=True, slots=True, kw_only=True)
class WorkflowDTO:
    project_id: str
    current_stage: str
    history: tuple[WorkflowStageTransitionDTO, ...]
