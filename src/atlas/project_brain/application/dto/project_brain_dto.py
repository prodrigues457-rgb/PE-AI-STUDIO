"""Project Brain aggregate DTO."""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime

from atlas.project_brain.application.dto.constraint_dto import ConstraintDTO
from atlas.project_brain.application.dto.decision_dto import DecisionDTO
from atlas.project_brain.application.dto.document_dto import DocumentDTO
from atlas.project_brain.application.dto.meeting_dto import MeetingDTO
from atlas.project_brain.application.dto.task_dto import TaskDTO
from atlas.project_brain.application.dto.workflow_dto import WorkflowDTO


@dataclass(frozen=True, slots=True, kw_only=True)
class ProjectBrainDTO:
    id: str
    project_name: str
    description: str | None
    budget: str | None
    schedule: str | None
    event_context: str | None
    client_name: str
    client_external_reference: str | None
    created_by: str
    created_at: datetime
    status: str
    workflow: WorkflowDTO
    documents: tuple[DocumentDTO, ...]
    decisions: tuple[DecisionDTO, ...]
    constraints: tuple[ConstraintDTO, ...]
    tasks: tuple[TaskDTO, ...]
    meetings: tuple[MeetingDTO, ...]
