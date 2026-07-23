"""Maps domain state to application DTOs."""

from __future__ import annotations

from atlas.project_brain.application.dto.constraint_dto import ConstraintDTO
from atlas.project_brain.application.dto.decision_dto import DecisionDTO
from atlas.project_brain.application.dto.document_dto import DocumentDTO
from atlas.project_brain.application.dto.meeting_dto import MeetingDTO
from atlas.project_brain.application.dto.project_brain_dto import ProjectBrainDTO
from atlas.project_brain.application.dto.source_reference_dto import SourceReferenceDTO
from atlas.project_brain.application.dto.task_dto import TaskDTO
from atlas.project_brain.application.dto.workflow_dto import WorkflowDTO, WorkflowStageTransitionDTO
from atlas.project_brain.domain.entities.constraint import Constraint
from atlas.project_brain.domain.entities.decision import Decision
from atlas.project_brain.domain.entities.document import Document
from atlas.project_brain.domain.entities.meeting import Meeting
from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.entities.task import Task
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from atlas.project_brain.domain.value_objects.workflow_state import WorkflowState
from shared.domain.types import ProjectId


class ProjectBrainMapper:
    """Translates domain objects into DTOs without exposing entity types outward."""

    @staticmethod
    def to_project_brain_dto(aggregate: ProjectBrain) -> ProjectBrainDTO:
        return ProjectBrainDTO(
            id=str(aggregate.id),
            project_name=aggregate.identity.name,
            description=aggregate.identity.description,
            budget=aggregate.identity.budget,
            schedule=aggregate.identity.schedule,
            event_context=aggregate.identity.event_context,
            client_name=aggregate.client.name,
            client_external_reference=aggregate.client.external_reference,
            created_by=str(aggregate.created_by),
            created_at=aggregate.created_at,
            status=aggregate.status.value,
            workflow=ProjectBrainMapper.to_workflow_dto(aggregate.id, aggregate.workflow_state),
            documents=tuple(
                ProjectBrainMapper.to_document_dto(aggregate.id, document)
                for document in aggregate.documents
            ),
            decisions=tuple(
                ProjectBrainMapper.to_decision_dto(aggregate.id, decision)
                for decision in aggregate.decisions
            ),
            constraints=tuple(
                ProjectBrainMapper.to_constraint_dto(aggregate.id, constraint)
                for constraint in aggregate.constraints
            ),
            tasks=tuple(
                ProjectBrainMapper.to_task_dto(aggregate.id, task) for task in aggregate.tasks
            ),
            meetings=tuple(
                ProjectBrainMapper.to_meeting_dto(aggregate.id, meeting)
                for meeting in aggregate.meetings
            ),
        )

    @staticmethod
    def to_workflow_dto(project_id: ProjectId, workflow_state: WorkflowState) -> WorkflowDTO:
        return WorkflowDTO(
            project_id=str(project_id),
            current_stage=workflow_state.current_stage.value,
            history=tuple(
                WorkflowStageTransitionDTO(
                    from_stage=transition.from_stage.value,
                    to_stage=transition.to_stage.value,
                    occurred_at=transition.occurred_at,
                )
                for transition in workflow_state.history
            ),
        )

    @staticmethod
    def to_source_reference_dto(reference: SourceReference) -> SourceReferenceDTO:
        document_id = str(reference.document_id) if reference.document_id is not None else None
        return SourceReferenceDTO(document_id=document_id, label=reference.label)

    @staticmethod
    def to_document_dto(project_id: ProjectId, document: Document) -> DocumentDTO:
        return DocumentDTO(
            id=str(document.id),
            project_id=str(project_id),
            document_type=document.document_type.value,
            title=document.title,
            uploaded_by=str(document.uploaded_by),
            ingested_at=document.ingested_at,
            ingestion_status=document.ingestion_status.value,
            raw_content_reference=document.raw_content_reference,
            parsed_content_reference=document.parsed_content_reference,
        )

    @staticmethod
    def to_decision_dto(project_id: ProjectId, decision: Decision) -> DecisionDTO:
        return DecisionDTO(
            id=str(decision.id),
            project_id=str(project_id),
            author_id=str(decision.authorship.author_id),
            assisted_by_ai=decision.authorship.assisted_by_ai,
            recorded_at=decision.recorded_at,
            question=decision.question,
            rationale=decision.rationale,
            alternatives_considered=decision.alternatives_considered,
            outcome=decision.outcome,
            source_references=tuple(
                ProjectBrainMapper.to_source_reference_dto(reference)
                for reference in decision.source_references
            ),
            supersedes=str(decision.supersedes) if decision.supersedes is not None else None,
        )

    @staticmethod
    def to_constraint_dto(project_id: ProjectId, constraint: Constraint) -> ConstraintDTO:
        return ConstraintDTO(
            id=str(constraint.id),
            project_id=str(project_id),
            description=constraint.description,
            category=constraint.category.value,
            severity=constraint.severity.value,
            source_references=tuple(
                ProjectBrainMapper.to_source_reference_dto(reference)
                for reference in constraint.source_references
            ),
            recorded_by=str(constraint.recorded_by),
            recorded_at=constraint.recorded_at,
        )

    @staticmethod
    def to_task_dto(project_id: ProjectId, task: Task) -> TaskDTO:
        return TaskDTO(
            id=str(task.id),
            project_id=str(project_id),
            title=task.title,
            assignee=str(task.assignee),
            workflow_stage=task.workflow_stage.value,
            status=task.status.value,
            linked_decision_id=(
                str(task.linked_decision_id) if task.linked_decision_id is not None else None
            ),
            linked_constraint_id=(
                str(task.linked_constraint_id) if task.linked_constraint_id is not None else None
            ),
            blocked_by=tuple(str(task_id) for task_id in task.blocked_by),
        )

    @staticmethod
    def to_meeting_dto(project_id: ProjectId, meeting: Meeting) -> MeetingDTO:
        return MeetingDTO(
            id=str(meeting.id),
            project_id=str(project_id),
            held_at=meeting.held_at,
            participants=tuple(str(participant) for participant in meeting.participants),
            summary=meeting.summary,
            action_items=meeting.action_items,
        )
