"""Tests for ProjectBrainMapper snapshot round-trips."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from atlas.project_brain.domain.value_objects.brand_profile import BrandProfile
from atlas.project_brain.domain.value_objects.client_reference import ClientReference
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from atlas.project_brain.domain.value_objects.source_reference import SourceReference
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from atlas.project_brain.infrastructure.mappers.project_brain_mapper import ProjectBrainMapper
from shared.domain.types import (
    ActorId,
    new_actor_id,
    new_constraint_id,
    new_decision_id,
    new_document_id,
    new_geometry_id,
    new_meeting_id,
    new_project_id,
    new_task_id,
)


def _minimal_project() -> ProjectBrain:
    project = ProjectBrain.create(
        project_name="Harbor Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
        project_id=new_project_id(),
        created_at=datetime(2026, 7, 22, 12, 0, tzinfo=UTC),
    )
    project.pull_events()
    return project


def _full_project() -> ProjectBrain:
    project_id = new_project_id()
    created_by = ActorId(value="architect-001")
    created_at = datetime(2026, 7, 22, 10, 0, tzinfo=UTC)
    project = ProjectBrain.create(
        project_name="Full Stack Tower",
        client=ClientReference(name="Beta Corp", external_reference="CRM-99"),
        created_by=created_by,
        description="Complete mapper fixture",
        budget="USD 50M",
        project_id=project_id,
        created_at=created_at,
    )
    project.pull_events()
    object.__setattr__(
        project,
        "brand_profile",
        BrandProfile(
            brand_name="Beta Brand",
            color_palette=("#112233", "#AABBCC"),
            typography="Inter",
        ),
    )
    document_id = new_document_id()
    project.register_document(
        document_type=DocumentType.PDF,
        title="Design Brief",
        uploaded_by=created_by,
        document_id=document_id,
        ingestion_status=IngestionStatus.PARSED,
        ingested_at=datetime(2026, 7, 22, 11, 0, tzinfo=UTC),
    )
    decision_id = new_decision_id()
    project.record_decision(
        author_id=created_by,
        question="Approve concept?",
        rationale="Client aligned",
        alternatives_considered=("Option A",),
        outcome="Approved",
        decision_id=decision_id,
        recorded_at=datetime(2026, 7, 22, 11, 30, tzinfo=UTC),
        source_references=(SourceReference(document_id=document_id, label="Brief"),),
    )
    constraint_id = new_constraint_id()
    project.add_constraint(
        description="Max height 120m",
        category=ConstraintCategory.TECHNICAL,
        severity=ConstraintSeverity.HARD,
        source_references=(SourceReference(label="Zoning"),),
        recorded_by=created_by,
        recorded_at=datetime(2026, 7, 22, 11, 45, tzinfo=UTC),
        constraint_id=constraint_id,
    )
    task_id = new_task_id()
    project.create_task(
        title="Review zoning",
        assignee=created_by,
        workflow_stage=WorkflowStage.KNOWLEDGE,
        linked_constraint_id=constraint_id,
        task_id=task_id,
        status=TaskStatus.IN_PROGRESS,
    )
    project.record_meeting(
        held_at=datetime(2026, 7, 22, 13, 0, tzinfo=UTC),
        participants=(created_by, ActorId(value="client-001")),
        summary="Design review",
        meeting_id=new_meeting_id(),
        action_items=("Send notes",),
    )
    _advance_to_geometry(project)
    project.register_geometry_reference(
        execution_engine=ExecutionEngine.RHINO,
        artifact_ref="tower.3dm",
        version="2",
        created_by=created_by,
        geometry_id=new_geometry_id(),
        created_at=datetime(2026, 7, 22, 14, 0, tzinfo=UTC),
    )
    project.pull_events()
    return project


def _advance_to_geometry(project: ProjectBrain) -> None:
    project.register_document(
        document_type=DocumentType.PDF,
        title="Parsed doc",
        uploaded_by=new_actor_id(),
        ingestion_status=IngestionStatus.PARSED,
    )
    project.pull_events()
    for _ in range(5):
        project.advance_workflow_stage()
        project.pull_events()


def test_mapper_round_trip_minimal_aggregate() -> None:
    original = _minimal_project()

    restored = ProjectBrainMapper.deserialize_aggregate(
        ProjectBrainMapper.serialize_aggregate(original)
    )

    assert restored.id == original.id
    assert restored.identity.name == original.identity.name
    assert restored.client == original.client
    assert restored.created_at == original.created_at
    assert restored.workflow_state.current_stage == original.workflow_state.current_stage
    assert restored.domain_events == ()


def test_mapper_round_trip_full_aggregate() -> None:
    original = _full_project()

    restored = ProjectBrainMapper.deserialize_aggregate(
        ProjectBrainMapper.serialize_aggregate(original)
    )

    assert restored.id == original.id
    assert restored.identity == original.identity
    assert restored.brand_profile == original.brand_profile
    assert len(restored.documents) == len(original.documents)
    assert restored.documents[0].title == original.documents[0].title
    assert len(restored.decisions) == 1
    assert restored.decisions[0].question == original.decisions[0].question
    assert len(restored.constraints) == 1
    assert len(restored.tasks) == 1
    assert restored.tasks[0].status == original.tasks[0].status
    assert len(restored.meetings) == 1
    assert len(restored.geometry_references) == 1
    assert restored.geometry_references[0].artifact_ref == "tower.3dm"
    assert len(restored.workflow_state.history) == len(original.workflow_state.history)


def test_mapper_row_round_trip() -> None:
    original = _full_project()
    updated_at = datetime(2026, 7, 22, 15, 0, tzinfo=UTC)

    row = ProjectBrainMapper.to_row(original, updated_at=updated_at)
    restored = ProjectBrainMapper.to_aggregate(row)

    assert row.id == str(original.id.value)
    assert row.snapshot_version == 1
    assert row.updated_at == updated_at
    assert restored.id == original.id
    assert restored.identity.name == original.identity.name


def test_mapper_clears_domain_events_on_load() -> None:
    project = _minimal_project()
    project.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
    )
    assert project.domain_events

    restored = ProjectBrainMapper.deserialize_aggregate(
        ProjectBrainMapper.serialize_aggregate(project)
    )

    assert restored.domain_events == ()


def test_mapper_handles_empty_collections_and_no_brand_profile() -> None:
    project = _minimal_project()

    restored = ProjectBrainMapper.deserialize_aggregate(
        ProjectBrainMapper.serialize_aggregate(project)
    )

    assert restored.brand_profile is None
    assert restored.documents == ()
    assert restored.decisions == ()
    assert restored.constraints == ()
    assert restored.tasks == ()
    assert restored.meetings == ()
    assert restored.geometry_references == ()


def test_mapper_rejects_unsupported_snapshot_version() -> None:
    from datetime import UTC, datetime

    from atlas.project_brain.infrastructure.persistence.models import ProjectBrainRow

    row = ProjectBrainRow(
        id="project-1",
        created_at=datetime(2026, 7, 22, tzinfo=UTC),
        updated_at=datetime(2026, 7, 22, tzinfo=UTC),
        snapshot_version=99,
        aggregate_data={"project_id": "project-1"},
    )

    with pytest.raises(ValueError, match="Unsupported snapshot version"):
        ProjectBrainMapper.to_aggregate(row)


def test_mapper_rejects_non_dict_snapshot_fragment() -> None:
    with pytest.raises(TypeError, match="Expected dict"):
        ProjectBrainMapper.deserialize_aggregate({"project_id": "x", "identity": "bad"})


def test_mapper_deserializes_naive_datetime_as_utc() -> None:
    original = _minimal_project()
    payload = ProjectBrainMapper.serialize_aggregate(original)
    payload["created_at"] = "2026-07-22T12:00:00"

    restored = ProjectBrainMapper.deserialize_aggregate(payload)

    assert restored.created_at.tzinfo is not None
    assert restored.created_at.hour == 12
