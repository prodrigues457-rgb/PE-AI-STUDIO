"""HTTP response models."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel


class ErrorDetail(BaseModel):
    """Validation error detail entry."""

    loc: list[str | int]
    msg: str
    type: str


class ErrorResponse(BaseModel):
    """Consistent API error envelope."""

    error: str
    message: str
    details: list[ErrorDetail] | None = None


class WorkflowStageTransitionResponse(BaseModel):
    from_stage: str
    to_stage: str
    occurred_at: datetime


class WorkflowResponse(BaseModel):
    project_id: str
    current_stage: str
    history: list[WorkflowStageTransitionResponse]


class DocumentResponse(BaseModel):
    id: str
    project_id: str
    document_type: str
    title: str
    uploaded_by: str
    ingested_at: datetime
    ingestion_status: str
    raw_content_reference: str | None
    parsed_content_reference: str | None


class SourceReferenceResponse(BaseModel):
    document_id: str | None
    label: str | None


class DecisionResponse(BaseModel):
    id: str
    project_id: str
    author_id: str
    assisted_by_ai: bool
    recorded_at: datetime
    question: str
    rationale: str
    alternatives_considered: tuple[str, ...]
    outcome: str
    source_references: list[SourceReferenceResponse]
    supersedes: str | None


class ConstraintResponse(BaseModel):
    id: str
    project_id: str
    description: str
    category: str
    severity: str
    recorded_at: datetime
    recorded_by: str
    source_references: list[SourceReferenceResponse]


class TaskResponse(BaseModel):
    id: str
    project_id: str
    title: str
    assignee: str
    workflow_stage: str
    status: str
    linked_decision_id: str | None
    linked_constraint_id: str | None
    blocked_by: list[str]


class MeetingResponse(BaseModel):
    id: str
    project_id: str
    held_at: datetime
    participants: list[str]
    summary: str


class ProjectBrainResponse(BaseModel):
    """Project Brain read model returned by the API."""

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
    workflow: WorkflowResponse
    documents: list[DocumentResponse]
    decisions: list[DecisionResponse]
    constraints: list[ConstraintResponse]
    tasks: list[TaskResponse]
    meetings: list[MeetingResponse]
