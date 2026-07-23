"""Maps application DTOs to API response models."""

from __future__ import annotations

from atlas.project_brain.api.models.responses import (
    ConstraintResponse,
    DecisionResponse,
    DocumentResponse,
    MeetingResponse,
    ProjectBrainResponse,
    SourceReferenceResponse,
    TaskResponse,
    WorkflowResponse,
    WorkflowStageTransitionResponse,
)
from atlas.project_brain.application.dto.constraint_dto import ConstraintDTO
from atlas.project_brain.application.dto.decision_dto import DecisionDTO
from atlas.project_brain.application.dto.document_dto import DocumentDTO
from atlas.project_brain.application.dto.meeting_dto import MeetingDTO
from atlas.project_brain.application.dto.project_brain_dto import ProjectBrainDTO
from atlas.project_brain.application.dto.source_reference_dto import SourceReferenceDTO
from atlas.project_brain.application.dto.task_dto import TaskDTO
from atlas.project_brain.application.dto.workflow_dto import WorkflowDTO, WorkflowStageTransitionDTO


class ResponseMapper:
    """Translates application DTOs into Pydantic response models."""

    @staticmethod
    def to_project_brain_response(dto: ProjectBrainDTO) -> ProjectBrainResponse:
        return ProjectBrainResponse(
            id=dto.id,
            project_name=dto.project_name,
            description=dto.description,
            budget=dto.budget,
            schedule=dto.schedule,
            event_context=dto.event_context,
            client_name=dto.client_name,
            client_external_reference=dto.client_external_reference,
            created_by=dto.created_by,
            created_at=dto.created_at,
            status=dto.status,
            workflow=ResponseMapper.to_workflow_response(dto.workflow),
            documents=[ResponseMapper.to_document_response(item) for item in dto.documents],
            decisions=[ResponseMapper.to_decision_response(item) for item in dto.decisions],
            constraints=[ResponseMapper.to_constraint_response(item) for item in dto.constraints],
            tasks=[ResponseMapper.to_task_response(item) for item in dto.tasks],
            meetings=[ResponseMapper.to_meeting_response(item) for item in dto.meetings],
        )

    @staticmethod
    def to_workflow_response(dto: WorkflowDTO) -> WorkflowResponse:
        return WorkflowResponse(
            project_id=dto.project_id,
            current_stage=dto.current_stage,
            history=[ResponseMapper.to_transition_response(item) for item in dto.history],
        )

    @staticmethod
    def to_transition_response(dto: WorkflowStageTransitionDTO) -> WorkflowStageTransitionResponse:
        return WorkflowStageTransitionResponse(
            from_stage=dto.from_stage,
            to_stage=dto.to_stage,
            occurred_at=dto.occurred_at,
        )

    @staticmethod
    def to_document_response(dto: DocumentDTO) -> DocumentResponse:
        return DocumentResponse(
            id=dto.id,
            project_id=dto.project_id,
            document_type=dto.document_type,
            title=dto.title,
            uploaded_by=dto.uploaded_by,
            ingested_at=dto.ingested_at,
            ingestion_status=dto.ingestion_status,
            raw_content_reference=dto.raw_content_reference,
            parsed_content_reference=dto.parsed_content_reference,
        )

    @staticmethod
    def to_source_reference_response(dto: SourceReferenceDTO) -> SourceReferenceResponse:
        return SourceReferenceResponse(document_id=dto.document_id, label=dto.label)

    @staticmethod
    def to_decision_response(dto: DecisionDTO) -> DecisionResponse:
        return DecisionResponse(
            id=dto.id,
            project_id=dto.project_id,
            author_id=dto.author_id,
            assisted_by_ai=dto.assisted_by_ai,
            recorded_at=dto.recorded_at,
            question=dto.question,
            rationale=dto.rationale,
            alternatives_considered=dto.alternatives_considered,
            outcome=dto.outcome,
            source_references=[
                ResponseMapper.to_source_reference_response(item) for item in dto.source_references
            ],
            supersedes=dto.supersedes,
        )

    @staticmethod
    def to_constraint_response(dto: ConstraintDTO) -> ConstraintResponse:
        return ConstraintResponse(
            id=dto.id,
            project_id=dto.project_id,
            description=dto.description,
            category=dto.category,
            severity=dto.severity,
            recorded_at=dto.recorded_at,
            recorded_by=dto.recorded_by,
            source_references=[
                ResponseMapper.to_source_reference_response(item) for item in dto.source_references
            ],
        )

    @staticmethod
    def to_task_response(dto: TaskDTO) -> TaskResponse:
        return TaskResponse(
            id=dto.id,
            project_id=dto.project_id,
            title=dto.title,
            assignee=dto.assignee,
            workflow_stage=dto.workflow_stage,
            status=dto.status,
            linked_decision_id=dto.linked_decision_id,
            linked_constraint_id=dto.linked_constraint_id,
            blocked_by=list(dto.blocked_by),
        )

    @staticmethod
    def to_meeting_response(dto: MeetingDTO) -> MeetingResponse:
        return MeetingResponse(
            id=dto.id,
            project_id=dto.project_id,
            held_at=dto.held_at,
            participants=list(dto.participants),
            summary=dto.summary,
        )
