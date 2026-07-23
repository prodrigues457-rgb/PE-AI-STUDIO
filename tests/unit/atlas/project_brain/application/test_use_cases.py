"""Use case orchestration tests."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.application.commands import (
    AddConstraintCommand,
    AdvanceWorkflowStageCommand,
    CompleteTaskCommand,
    CreateProjectBrainCommand,
    RecordDecisionCommand,
    RegisterDocumentCommand,
    ScheduleMeetingCommand,
    SourceReferenceInput,
)
from atlas.project_brain.application.use_cases import (
    AddConstraintUseCase,
    AdvanceWorkflowStageUseCase,
    CompleteTaskUseCase,
    CreateProjectBrainUseCase,
    RecordDecisionUseCase,
    RegisterDocumentUseCase,
    ScheduleMeetingUseCase,
)
from atlas.project_brain.application.use_cases._loader import load_project_brain
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from atlas.project_brain.domain.value_objects.document_type import DocumentType
from atlas.project_brain.domain.value_objects.ingestion_status import IngestionStatus
from atlas.project_brain.domain.value_objects.task_status import TaskStatus
from atlas.project_brain.domain.value_objects.workflow_stage import WorkflowStage
from shared.domain.errors import BusinessRuleViolationError, InvariantViolationError
from shared.domain.types import ActorId, new_actor_id, new_decision_id, new_project_id, new_task_id

from .conftest import (
    InMemoryProjectBrainRepository,
    build_project,
)


def test_create_project_brain_use_case_persists_and_returns_dto() -> None:
    repository = InMemoryProjectBrainRepository()
    use_case = CreateProjectBrainUseCase(repository)
    dto = use_case.execute(
        CreateProjectBrainCommand(
            project_name="Harbor Tower",
            client_name="Acme Corp",
            created_by=new_actor_id(),
        )
    )
    assert dto.project_name == "Harbor Tower"
    assert repository.exists(dto.id)


def test_register_document_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = RegisterDocumentUseCase(repository)
    dto = use_case.execute(
        RegisterDocumentCommand(
            project_id=project.id,
            document_type=DocumentType.PDF,
            title="Brief",
            uploaded_by=new_actor_id(),
        )
    )
    assert dto.title == "Brief"
    stored = repository.get_by_id(project.id)
    assert stored is not None
    assert len(stored.documents) == 1


def test_record_decision_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = RecordDecisionUseCase(repository)
    dto = use_case.execute(
        RecordDecisionCommand(
            project_id=project.id,
            author_id=ActorId(value="architect-001"),
            question="Approve?",
            rationale="Ready",
            alternatives_considered=(),
            outcome="Approved",
        )
    )
    assert dto.author_id == "architect-001"


def test_record_decision_rejects_ai_author() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = RecordDecisionUseCase(repository)
    with pytest.raises(BusinessRuleViolationError):
        use_case.execute(
            RecordDecisionCommand(
                project_id=project.id,
                author_id=ActorId(value="ai:bot"),
                question="Approve?",
                rationale="Ready",
                alternatives_considered=(),
                outcome="Approved",
            )
        )


def test_add_constraint_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = AddConstraintUseCase(repository)
    dto = use_case.execute(
        AddConstraintCommand(
            project_id=project.id,
            description="Height limit",
            category=ConstraintCategory.TECHNICAL,
            severity=ConstraintSeverity.HARD,
            source_references=(SourceReferenceInput(label="Code"),),
            recorded_by=new_actor_id(),
        )
    )
    assert dto.category == ConstraintCategory.TECHNICAL.value


def test_schedule_meeting_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = ScheduleMeetingUseCase(repository)
    dto = use_case.execute(
        ScheduleMeetingCommand(
            project_id=project.id,
            held_at=datetime(2026, 7, 22, 15, 0, tzinfo=UTC),
            participants=(new_actor_id(),),
            summary="Kickoff",
        )
    )
    assert dto.summary == "Kickoff"


def test_advance_workflow_stage_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    project.register_document(
        document_type=DocumentType.PDF,
        title="Brief",
        uploaded_by=new_actor_id(),
        ingestion_status=IngestionStatus.PARSED,
    )
    project.pull_events()
    repository.save(project)
    use_case = AdvanceWorkflowStageUseCase(repository)
    dto = use_case.execute(AdvanceWorkflowStageCommand(project_id=project.id))
    assert dto.current_stage == WorkflowStage.UNDERSTANDING.value


def test_complete_task_use_case() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    decision_id = new_decision_id()
    project.record_decision(
        author_id=ActorId(value="architect-001"),
        question="Approve?",
        rationale="Ready",
        alternatives_considered=(),
        outcome="Approved",
        decision_id=decision_id,
    )
    task_id = new_task_id()
    project.create_task(
        title="Review brief",
        assignee=new_actor_id(),
        workflow_stage=WorkflowStage.KNOWLEDGE,
        linked_decision_id=decision_id,
        task_id=task_id,
        status=TaskStatus.OPEN,
    )
    project.pull_events()
    repository.save(project)
    use_case = CompleteTaskUseCase(repository)
    dto = use_case.execute(CompleteTaskCommand(project_id=project.id, task_id=task_id))
    assert dto.status == TaskStatus.DONE.value


def test_load_project_brain_raises_when_missing() -> None:
    repository = InMemoryProjectBrainRepository()
    with pytest.raises(InvariantViolationError, match="not found"):
        load_project_brain(repository, new_project_id())


def test_complete_task_raises_when_task_missing() -> None:
    repository = InMemoryProjectBrainRepository()
    project = build_project()
    repository.save(project)
    use_case = CompleteTaskUseCase(repository)
    with pytest.raises(InvariantViolationError, match="Task"):
        use_case.execute(CompleteTaskCommand(project_id=project.id, task_id=new_task_id()))
