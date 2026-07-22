"""Tests for the ProjectBrain aggregate root."""

from __future__ import annotations

from datetime import UTC, datetime
from uuid import UUID

import pytest

from atlas.project_brain.domain import (
    ClientReference,
    ConstraintAdded,
    ConstraintCategory,
    ConstraintSeverity,
    DecisionRecorded,
    DocumentRegistered,
    DocumentType,
    IngestionStatus,
    ProjectBrain,
    ProjectBrainCreated,
    ProjectLifecycleStatus,
    SourceReference,
)
from shared.domain.errors import (
    BusinessRuleViolationError,
    DomainValidationError,
    InvariantViolationError,
)
from shared.domain.types import (
    ActorId,
    new_actor_id,
    new_decision_id,
    new_document_id,
    new_project_id,
)


def _create_project() -> ProjectBrain:
    return ProjectBrain.create(
        project_name="Harbor Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
    )


def test_create_project_brain_assigns_identity_and_lifecycle() -> None:
    project_id = new_project_id()
    created_by = new_actor_id()
    created_at = datetime(2026, 7, 22, 15, 0, tzinfo=UTC)
    client = ClientReference(name="Acme Corp", external_reference="CRM-42")

    project_brain = ProjectBrain.create(
        project_name="Harbor Tower",
        client=client,
        created_by=created_by,
        description="Mixed-use waterfront tower",
        budget="USD 120M",
        project_id=project_id,
        created_at=created_at,
    )

    assert project_brain.id == project_id
    assert project_brain.identity.name == "Harbor Tower"
    assert project_brain.client == client
    assert project_brain.status is ProjectLifecycleStatus.ACTIVE
    assert project_brain.documents == ()
    assert project_brain.decisions == ()
    assert project_brain.constraints == ()
    assert project_brain.workflow_state.current_stage.name == "KNOWLEDGE"
    assert project_brain.brand_profile is None
    assert project_brain.tasks == ()
    assert project_brain.meetings == ()
    assert project_brain.geometry_references == ()


def test_create_emits_project_brain_created_event() -> None:
    project_brain = _create_project()
    events = project_brain.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], ProjectBrainCreated)


def test_register_document_appends_and_emits_event() -> None:
    project_brain = _create_project()
    project_brain.pull_events()
    uploaded_by = new_actor_id()

    document = project_brain.register_document(
        document_type=DocumentType.PDF,
        title="Design Brief",
        uploaded_by=uploaded_by,
    )

    assert len(project_brain.documents) == 1
    assert project_brain.documents[0] == document
    events = project_brain.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], DocumentRegistered)
    assert events[0].document_id == document.id


def test_register_document_rejects_duplicate_id() -> None:
    project_brain = _create_project()
    document_id = new_document_id()
    project_brain.register_document(
        document_type=DocumentType.PDF,
        title="First",
        uploaded_by=new_actor_id(),
        document_id=document_id,
    )

    with pytest.raises(InvariantViolationError, match="already exists"):
        project_brain.register_document(
            document_type=DocumentType.PDF,
            title="Second",
            uploaded_by=new_actor_id(),
            document_id=document_id,
        )


def test_update_document_ingestion_status_through_aggregate() -> None:
    project_brain = _create_project()
    document = project_brain.register_document(
        document_type=DocumentType.PDF,
        title="Manual",
        uploaded_by=new_actor_id(),
    )

    project_brain.update_document_ingestion_status(document.id, IngestionStatus.PARSING)
    assert project_brain.documents[0].ingestion_status is IngestionStatus.PARSING


def test_record_decision_appends_immutable_decision() -> None:
    project_brain = _create_project()
    author = ActorId(value="architect-001")

    decision = project_brain.record_decision(
        author_id=author,
        question="Foundation type?",
        rationale="Soil report indicates high water table",
        alternatives_considered=("Raft", "Pile"),
        outcome="Pile foundation",
        assisted_by_ai=True,
    )

    assert len(project_brain.decisions) == 1
    assert decision.authorship.assisted_by_ai is True
    events = project_brain.pull_events()
    assert any(isinstance(event, ProjectBrainCreated) for event in events) or len(events) >= 1


def test_record_decision_emits_event_and_supports_superseding() -> None:
    project_brain = _create_project()
    project_brain.pull_events()
    original = project_brain.record_decision(
        author_id=ActorId(value="architect-001"),
        question="Original",
        rationale="Initial",
        alternatives_considered=(),
        outcome="Initial outcome",
    )
    project_brain.pull_events()

    revised = project_brain.record_decision(
        author_id=ActorId(value="architect-001"),
        question="Revised",
        rationale="New data",
        alternatives_considered=(),
        outcome="Revised outcome",
        supersedes=original.id,
    )

    assert revised.supersedes == original.id
    events = project_brain.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], DecisionRecorded)


def test_record_decision_rejects_ai_author() -> None:
    project_brain = _create_project()

    with pytest.raises(BusinessRuleViolationError):
        project_brain.record_decision(
            author_id=ActorId(value="ai:assistant"),
            question="Invalid",
            rationale="Invalid",
            alternatives_considered=(),
            outcome="Invalid",
        )


def test_record_decision_requires_existing_superseded_decision() -> None:
    project_brain = _create_project()

    with pytest.raises(InvariantViolationError, match="not found"):
        project_brain.record_decision(
            author_id=ActorId(value="architect-001"),
            question="Revised",
            rationale="Missing original",
            alternatives_considered=(),
            outcome="Outcome",
            supersedes=new_decision_id(),
        )


def test_add_constraint_appends_and_emits_event() -> None:
    project_brain = _create_project()
    project_brain.pull_events()
    recorded_by = new_actor_id()
    sources = (SourceReference(label="Client brief"),)

    constraint = project_brain.add_constraint(
        description="Maximum height 45m",
        category=ConstraintCategory.TECHNICAL,
        severity=ConstraintSeverity.HARD,
        source_references=sources,
        recorded_by=recorded_by,
    )

    assert len(project_brain.constraints) == 1
    assert project_brain.constraints[0] == constraint
    events = project_brain.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], ConstraintAdded)


def test_mutations_require_active_project() -> None:
    project_brain = _create_project()
    object.__setattr__(project_brain, "status", ProjectLifecycleStatus.ARCHIVED)

    with pytest.raises(InvariantViolationError, match="not active"):
        project_brain.register_document(
            document_type=DocumentType.PDF,
            title="Blocked",
            uploaded_by=new_actor_id(),
        )


def test_to_canonical_view_includes_owned_entities() -> None:
    project_brain = _create_project()
    project_brain.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
    )
    project_brain.record_decision(
        author_id=ActorId(value="architect-001"),
        question="Q",
        rationale="R",
        alternatives_considered=(),
        outcome="O",
    )
    project_brain.add_constraint(
        description="Budget limit",
        category=ConstraintCategory.BUDGET,
        severity=ConstraintSeverity.SOFT,
        source_references=(SourceReference(label="Estimate"),),
        recorded_by=new_actor_id(),
    )

    snapshot = project_brain.to_canonical_view()
    assert len(snapshot.documents) == 1
    assert len(snapshot.decisions) == 1
    assert len(snapshot.constraints) == 1
    assert snapshot.workflow_state.current_stage.name == "KNOWLEDGE"
    assert snapshot.brand_profile is None
    assert snapshot.tasks == ()
    assert snapshot.meetings == ()
    assert snapshot.geometry_references == ()


def test_aggregate_exposes_read_only_entity_views() -> None:
    project_brain = _create_project()
    project_brain.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
    )

    documents = project_brain.documents
    assert len(documents) == 1
    assert isinstance(documents, tuple)


def test_create_rejects_empty_project_name() -> None:
    with pytest.raises(DomainValidationError, match="Project name"):
        ProjectBrain.create(
            project_name="   ",
            client=ClientReference(name="Client"),
            created_by=new_actor_id(),
        )


def test_entities_with_same_id_are_equal_regardless_of_name() -> None:
    project_id = new_project_id()
    created_by = new_actor_id()
    client = ClientReference(name="Client")

    first = ProjectBrain.create(
        project_name="Alpha",
        client=client,
        created_by=created_by,
        project_id=project_id,
    )
    second = ProjectBrain.create(
        project_name="Beta",
        client=client,
        created_by=created_by,
        project_id=project_id,
    )

    assert first == second


def test_new_project_id_is_unique_by_default() -> None:
    first = _create_project()
    second = _create_project()
    assert first.id != second.id
    UUID(str(first.id))
