"""Task DTO."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True, kw_only=True)
class TaskDTO:
    id: str
    project_id: str
    title: str
    assignee: str
    workflow_stage: str
    status: str
    linked_decision_id: str | None
    linked_constraint_id: str | None
    blocked_by: tuple[str, ...]
