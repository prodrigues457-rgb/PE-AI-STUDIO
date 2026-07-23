"""Maps Project Brain aggregates to persistence rows and back."""

from __future__ import annotations

from datetime import UTC, datetime
from enum import Enum

from atlas.project_brain.domain.entities.constraint import Constraint
from atlas.project_brain.domain.entities.decision import Decision
from atlas.project_brain.domain.entities.document import Document
from atlas.project_brain.domain.entities.meeting import Meeting
from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.entities.task import Task
from atlas.project_brain.domain.value_objects.authorship_attribution import AuthorshipAttribution
from atlas.project_brain.domain.value_objects.brand_profile import BrandProfile
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from atlas.project_brain.domain.value_objects.geometry_reference import GeometryReference
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from atlas.project_brain.domain.value_objects.project_identity import ProjectIdentity
from atlas.project_brain.domain.value_objects.project_lifecycle_status import (
    ProjectLifecycleStatus,
)
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from atlas.project_brain.domain.value_objects.workflow_state import (
    WorkflowStageTransition,
    WorkflowState,
)
from atlas.project_brain.infrastructure.persistence.models import ProjectBrainRow
from shared.domain.types import (
    ActorId,
    ConstraintId,
    DecisionId,
    DocumentId,
    GeometryId,
    MeetingId,
    ProjectId,
    TaskId,
)

SNAPSHOT_VERSION = 1


class ProjectBrainMapper:
    """Translates aggregates to whole-aggregate snapshot rows."""

    @staticmethod
    def to_row(
        aggregate: ProjectBrain,
        *,
        updated_at: datetime | None = None,
    ) -> ProjectBrainRow:
        timestamp = updated_at or datetime.now(tz=UTC)
        return ProjectBrainRow(
            id=str(aggregate.id.value),
            created_at=aggregate.created_at,
            updated_at=timestamp,
            snapshot_version=SNAPSHOT_VERSION,
            aggregate_data=ProjectBrainMapper.serialize_aggregate(aggregate),
        )

    @staticmethod
    def to_aggregate(row: ProjectBrainRow) -> ProjectBrain:
        if row.snapshot_version != SNAPSHOT_VERSION:
            msg = f"Unsupported snapshot version {row.snapshot_version}"
            raise ValueError(msg)
        return ProjectBrainMapper.deserialize_aggregate(row.aggregate_data)

    @staticmethod
    def serialize_aggregate(aggregate: ProjectBrain) -> dict[str, object]:
        return {
            "project_id": _id_value(aggregate.id),
            "identity": _serialize_identity(aggregate.identity),
            "client": _serialize_client(aggregate.client),
            "created_by": _id_value(aggregate.created_by),
            "created_at": _serialize_datetime(aggregate.created_at),
            "status": aggregate.status.value,
            "workflow_state": _serialize_workflow_state(aggregate.workflow_state),
            "brand_profile": (
                _serialize_brand_profile(aggregate.brand_profile)
                if aggregate.brand_profile is not None
                else None
            ),
            "documents": [_serialize_document(document) for document in aggregate.documents],
            "decisions": [_serialize_decision(decision) for decision in aggregate.decisions],
            "constraints": [
                _serialize_constraint(constraint) for constraint in aggregate.constraints
            ],
            "tasks": [_serialize_task(task) for task in aggregate.tasks],
            "meetings": [_serialize_meeting(meeting) for meeting in aggregate.meetings],
            "geometry_references": [
                _serialize_geometry_reference(reference)
                for reference in aggregate.geometry_references
            ],
        }

    @staticmethod
    def deserialize_aggregate(data: dict[str, object]) -> ProjectBrain:
        aggregate = ProjectBrain(
            id=ProjectId(value=str(data["project_id"])),
            identity=_deserialize_identity(_as_dict(data["identity"])),
            client=_deserialize_client(_as_dict(data["client"])),
            created_by=ActorId(value=str(data["created_by"])),
            created_at=_deserialize_datetime(str(data["created_at"])),
            status=ProjectLifecycleStatus(str(data["status"])),
            workflow_state=_deserialize_workflow_state(_as_dict(data["workflow_state"])),
            brand_profile=(
                _deserialize_brand_profile(_as_dict(data["brand_profile"]))
                if data.get("brand_profile") is not None
                else None
            ),
        )
        object.__setattr__(
            aggregate,
            "_documents",
            [_deserialize_document(_as_dict(item)) for item in _as_list(data["documents"])],
        )
        object.__setattr__(
            aggregate,
            "_decisions",
            [_deserialize_decision(_as_dict(item)) for item in _as_list(data["decisions"])],
        )
        object.__setattr__(
            aggregate,
            "_constraints",
            [_deserialize_constraint(_as_dict(item)) for item in _as_list(data["constraints"])],
        )
        object.__setattr__(
            aggregate,
            "_tasks",
            [_deserialize_task(_as_dict(item)) for item in _as_list(data["tasks"])],
        )
        object.__setattr__(
            aggregate,
            "_meetings",
            [_deserialize_meeting(_as_dict(item)) for item in _as_list(data["meetings"])],
        )
        object.__setattr__(
            aggregate,
            "_geometry_references",
            [
                _deserialize_geometry_reference(_as_dict(item))
                for item in _as_list(data["geometry_references"])
            ],
        )
        aggregate.pull_events()
        return aggregate


def _id_value(
    identifier: ProjectId
    | ActorId
    | DocumentId
    | DecisionId
    | ConstraintId
    | TaskId
    | MeetingId
    | GeometryId,
) -> str:
    return identifier.value


def _serialize_datetime(value: datetime) -> str:
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.astimezone(UTC).isoformat()


def _deserialize_datetime(value: str) -> datetime:
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=UTC)
    return parsed.astimezone(UTC)


def _enum_value(value: Enum) -> str:
    return str(value.value)


def _as_dict(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        msg = f"Expected dict snapshot fragment, got {type(value)!r}"
        raise TypeError(msg)
    return value


def _as_list(value: object) -> list[object]:
    if not isinstance(value, list):
        msg = f"Expected list snapshot fragment, got {type(value)!r}"
        raise TypeError(msg)
    return value


def _serialize_identity(identity: ProjectIdentity) -> dict[str, object]:
    return {
        "name": identity.name,
        "description": identity.description,
        "budget": identity.budget,
        "schedule": identity.schedule,
        "event_context": identity.event_context,
    }


def _deserialize_identity(data: dict[str, object]) -> ProjectIdentity:
    return ProjectIdentity(
        name=str(data["name"]),
        description=_optional_str(data.get("description")),
        budget=_optional_str(data.get("budget")),
        schedule=_optional_str(data.get("schedule")),
        event_context=_optional_str(data.get("event_context")),
    )


def _serialize_client(client: ClientReference) -> dict[str, object]:
    return {
        "name": client.name,
        "external_reference": client.external_reference,
    }


def _deserialize_client(data: dict[str, object]) -> ClientReference:
    return ClientReference(
        name=str(data["name"]),
        external_reference=_optional_str(data.get("external_reference")),
    )


def _serialize_brand_profile(profile: BrandProfile) -> dict[str, object]:
    return {
        "brand_name": profile.brand_name,
        "color_palette": list(profile.color_palette),
        "typography": profile.typography,
        "tone_of_voice": profile.tone_of_voice,
        "spatial_guidelines": profile.spatial_guidelines,
    }


def _deserialize_brand_profile(data: dict[str, object]) -> BrandProfile:
    palette = data.get("color_palette", [])
    return BrandProfile(
        brand_name=str(data["brand_name"]),
        color_palette=tuple(str(item) for item in _as_list(palette)),
        typography=_optional_str(data.get("typography")),
        tone_of_voice=_optional_str(data.get("tone_of_voice")),
        spatial_guidelines=_optional_str(data.get("spatial_guidelines")),
    )


def _serialize_workflow_state(state: WorkflowState) -> dict[str, object]:
    return {
        "current_stage": _enum_value(state.current_stage),
        "history": [_serialize_transition(transition) for transition in state.history],
    }


def _serialize_transition(transition: WorkflowStageTransition) -> dict[str, object]:
    return {
        "from_stage": _enum_value(transition.from_stage),
        "to_stage": _enum_value(transition.to_stage),
        "occurred_at": _serialize_datetime(transition.occurred_at),
    }


def _deserialize_workflow_state(data: dict[str, object]) -> WorkflowState:
    return WorkflowState(
        current_stage=WorkflowStage(str(data["current_stage"])),
        history=tuple(
            _deserialize_transition(_as_dict(item)) for item in _as_list(data.get("history", []))
        ),
    )


def _deserialize_transition(data: dict[str, object]) -> WorkflowStageTransition:
    return WorkflowStageTransition(
        from_stage=WorkflowStage(str(data["from_stage"])),
        to_stage=WorkflowStage(str(data["to_stage"])),
        occurred_at=_deserialize_datetime(str(data["occurred_at"])),
    )


def _serialize_document(document: Document) -> dict[str, object]:
    return {
        "id": _id_value(document.id),
        "document_type": _enum_value(document.document_type),
        "title": document.title,
        "uploaded_by": _id_value(document.uploaded_by),
        "ingested_at": _serialize_datetime(document.ingested_at),
        "ingestion_status": _enum_value(document.ingestion_status),
        "raw_content_reference": document.raw_content_reference,
        "parsed_content_reference": document.parsed_content_reference,
    }


def _deserialize_document(data: dict[str, object]) -> Document:
    return Document(
        id=DocumentId(value=str(data["id"])),
        document_type=DocumentType(str(data["document_type"])),
        title=str(data["title"]),
        uploaded_by=ActorId(value=str(data["uploaded_by"])),
        ingested_at=_deserialize_datetime(str(data["ingested_at"])),
        ingestion_status=IngestionStatus(str(data["ingestion_status"])),
        raw_content_reference=_optional_str(data.get("raw_content_reference")),
        parsed_content_reference=_optional_str(data.get("parsed_content_reference")),
    )


def _serialize_decision(decision: Decision) -> dict[str, object]:
    return {
        "id": _id_value(decision.id),
        "authorship": _serialize_authorship(decision.authorship),
        "recorded_at": _serialize_datetime(decision.recorded_at),
        "question": decision.question,
        "rationale": decision.rationale,
        "alternatives_considered": list(decision.alternatives_considered),
        "outcome": decision.outcome,
        "source_references": [
            _serialize_source_reference(reference) for reference in decision.source_references
        ],
        "supersedes": _id_value(decision.supersedes) if decision.supersedes is not None else None,
    }


def _deserialize_decision(data: dict[str, object]) -> Decision:
    supersedes = data.get("supersedes")
    return Decision(
        id=DecisionId(value=str(data["id"])),
        authorship=_deserialize_authorship(_as_dict(data["authorship"])),
        recorded_at=_deserialize_datetime(str(data["recorded_at"])),
        question=str(data["question"]),
        rationale=str(data["rationale"]),
        alternatives_considered=tuple(
            str(item) for item in _as_list(data.get("alternatives_considered", []))
        ),
        outcome=str(data["outcome"]),
        source_references=tuple(
            _deserialize_source_reference(_as_dict(item))
            for item in _as_list(data.get("source_references", []))
        ),
        supersedes=DecisionId(value=str(supersedes)) if supersedes is not None else None,
    )


def _serialize_authorship(authorship: AuthorshipAttribution) -> dict[str, object]:
    return {
        "author_id": _id_value(authorship.author_id),
        "assisted_by_ai": authorship.assisted_by_ai,
    }


def _deserialize_authorship(data: dict[str, object]) -> AuthorshipAttribution:
    return AuthorshipAttribution(
        author_id=ActorId(value=str(data["author_id"])),
        assisted_by_ai=bool(data.get("assisted_by_ai", False)),
    )


def _serialize_source_reference(reference: SourceReference) -> dict[str, object]:
    document_id_value = (
        _id_value(reference.document_id) if reference.document_id is not None else None
    )
    return {
        "document_id": document_id_value,
        "label": reference.label,
    }


def _deserialize_source_reference(data: dict[str, object]) -> SourceReference:
    document_id = data.get("document_id")
    return SourceReference(
        document_id=DocumentId(value=str(document_id)) if document_id is not None else None,
        label=_optional_str(data.get("label")),
    )


def _serialize_constraint(constraint: Constraint) -> dict[str, object]:
    return {
        "id": _id_value(constraint.id),
        "description": constraint.description,
        "category": _enum_value(constraint.category),
        "severity": _enum_value(constraint.severity),
        "source_references": [
            _serialize_source_reference(reference) for reference in constraint.source_references
        ],
        "recorded_by": _id_value(constraint.recorded_by),
        "recorded_at": _serialize_datetime(constraint.recorded_at),
    }


def _deserialize_constraint(data: dict[str, object]) -> Constraint:
    return Constraint(
        id=ConstraintId(value=str(data["id"])),
        description=str(data["description"]),
        category=ConstraintCategory(str(data["category"])),
        severity=ConstraintSeverity(str(data["severity"])),
        source_references=tuple(
            _deserialize_source_reference(_as_dict(item))
            for item in _as_list(data.get("source_references", []))
        ),
        recorded_by=ActorId(value=str(data["recorded_by"])),
        recorded_at=_deserialize_datetime(str(data["recorded_at"])),
    )


def _serialize_task(task: Task) -> dict[str, object]:
    return {
        "id": _id_value(task.id),
        "title": task.title,
        "assignee": _id_value(task.assignee),
        "workflow_stage": _enum_value(task.workflow_stage),
        "status": _enum_value(task.status),
        "linked_decision_id": (
            _id_value(task.linked_decision_id) if task.linked_decision_id is not None else None
        ),
        "linked_constraint_id": (
            _id_value(task.linked_constraint_id)
            if task.linked_constraint_id is not None
            else None
        ),
        "blocked_by": [_id_value(task_id) for task_id in task.blocked_by],
    }


def _deserialize_task(data: dict[str, object]) -> Task:
    linked_decision = data.get("linked_decision_id")
    linked_constraint = data.get("linked_constraint_id")
    return Task(
        id=TaskId(value=str(data["id"])),
        title=str(data["title"]),
        assignee=ActorId(value=str(data["assignee"])),
        workflow_stage=WorkflowStage(str(data["workflow_stage"])),
        status=TaskStatus(str(data["status"])),
        linked_decision_id=(
            DecisionId(value=str(linked_decision)) if linked_decision is not None else None
        ),
        linked_constraint_id=(
            ConstraintId(value=str(linked_constraint)) if linked_constraint is not None else None
        ),
        blocked_by=tuple(TaskId(value=str(item)) for item in _as_list(data.get("blocked_by", []))),
    )


def _serialize_meeting(meeting: Meeting) -> dict[str, object]:
    return {
        "id": _id_value(meeting.id),
        "held_at": _serialize_datetime(meeting.held_at),
        "participants": [_id_value(participant) for participant in meeting.participants],
        "summary": meeting.summary,
        "action_items": list(meeting.action_items),
    }


def _deserialize_meeting(data: dict[str, object]) -> Meeting:
    return Meeting(
        id=MeetingId(value=str(data["id"])),
        held_at=_deserialize_datetime(str(data["held_at"])),
        participants=tuple(
            ActorId(value=str(item)) for item in _as_list(data.get("participants", []))
        ),
        summary=str(data["summary"]),
        action_items=tuple(str(item) for item in _as_list(data.get("action_items", []))),
    )


def _serialize_geometry_reference(reference: GeometryReference) -> dict[str, object]:
    return {
        "id": _id_value(reference.id),
        "execution_engine": _enum_value(reference.execution_engine),
        "artifact_ref": reference.artifact_ref,
        "version": reference.version,
        "created_at": _serialize_datetime(reference.created_at),
        "created_by": _id_value(reference.created_by),
    }


def _deserialize_geometry_reference(data: dict[str, object]) -> GeometryReference:
    return GeometryReference(
        id=GeometryId(value=str(data["id"])),
        execution_engine=ExecutionEngine(str(data["execution_engine"])),
        artifact_ref=str(data["artifact_ref"]),
        version=str(data["version"]),
        created_at=_deserialize_datetime(str(data["created_at"])),
        created_by=ActorId(value=str(data["created_by"])),
    )


def _optional_str(value: object | None) -> str | None:
    if value is None:
        return None
    return str(value)
