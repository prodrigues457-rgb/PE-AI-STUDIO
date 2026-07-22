"""ProjectBrain workflow and geometry constitution tests."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain import (
    ClientReference,
    ConstraintCategory,
    ConstraintSeverity,
    DocumentType,
    ExecutionEngine,
    IngestionStatus,
    ProjectBrain,
    WorkflowAdvanced,
    ProjectStageBlocked,
    SourceReference,
    WorkflowStage,
)
from shared.domain.errors import BusinessRuleViolationError
from shared.domain.types import ActorId, new_actor_id


def _create_project() -> ProjectBrain:
    return ProjectBrain.create(
        project_name="Harbor Tower",
        client=ClientReference(name="Acme Corp"),
        created_by=new_actor_id(),
    )


def _record_decision(project: ProjectBrain) -> None:
    project.record_decision(
        author_id=ActorId(value="architect-001"),
        question="Approve?",
        rationale="Ready",
        alternatives_considered=(),
        outcome="Approved",
    )


def _advance_to_geometry(project: ProjectBrain) -> None:
    document = project.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
        ingestion_status=IngestionStatus.PARSING,
    )
    project.update_document_ingestion_status(document.id, IngestionStatus.PARSED)
    project.advance_workflow_stage()

    project.add_constraint(
        description="Height limit",
        category=ConstraintCategory.TECHNICAL,
        severity=ConstraintSeverity.HARD,
        source_references=(SourceReference(label="Code"),),
        recorded_by=new_actor_id(),
    )
    project.advance_workflow_stage()

    _record_decision(project)
    project.advance_workflow_stage()
    project.advance_workflow_stage()
    project.advance_workflow_stage()


def test_new_project_starts_at_knowledge_stage() -> None:
    project = _create_project()
    assert project.workflow_state.current_stage is WorkflowStage.KNOWLEDGE


def test_advance_workflow_blocked_without_parsed_document() -> None:
    project = _create_project()
    project.pull_events()

    with pytest.raises(BusinessRuleViolationError, match="Parsed status"):
        project.advance_workflow_stage()

    events = project.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], ProjectStageBlocked)
    assert events[0].attempted_stage is WorkflowStage.UNDERSTANDING


def test_advance_workflow_emits_workflow_advanced() -> None:
    project = _create_project()
    document = project.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
        ingestion_status=IngestionStatus.PARSED,
    )
    project.pull_events()

    project.advance_workflow_stage()

    assert project.workflow_state.current_stage is WorkflowStage.UNDERSTANDING
    events = project.pull_events()
    assert len(events) == 1
    assert isinstance(events[0], WorkflowAdvanced)
    assert events[0].from_stage is WorkflowStage.KNOWLEDGE
    assert events[0].to_stage is WorkflowStage.UNDERSTANDING
    assert document.ingestion_status is IngestionStatus.PARSED


def test_register_geometry_blocked_before_geometry_stage() -> None:
    project = _create_project()
    project.pull_events()

    with pytest.raises(BusinessRuleViolationError, match="knowledge before geometry"):
        project.register_geometry_reference(
            execution_engine=ExecutionEngine.RHINO,
            artifact_ref="tower.3dm",
            version="1",
            created_by=new_actor_id(),
        )

    events = project.pull_events()
    assert len(events) == 1
    blocked = events[0]
    assert isinstance(blocked, ProjectStageBlocked)
    assert blocked.from_stage is WorkflowStage.KNOWLEDGE
    assert blocked.attempted_stage is WorkflowStage.GEOMETRY


def test_register_geometry_allowed_at_geometry_stage() -> None:
    project = _create_project()
    _advance_to_geometry(project)

    reference = project.register_geometry_reference(
        execution_engine=ExecutionEngine.RHINO,
        artifact_ref="tower.3dm",
        version="1",
        created_by=new_actor_id(),
        created_at=datetime(2026, 7, 22, 16, 0, tzinfo=UTC),
    )

    assert project.workflow_state.current_stage is WorkflowStage.GEOMETRY
    assert len(project.geometry_references) == 1
    assert project.geometry_references[0] == reference
