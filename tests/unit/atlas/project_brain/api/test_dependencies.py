"""Dependency injection wiring tests."""

from __future__ import annotations

from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from atlas.project_brain.api import create_app, create_container
from atlas.project_brain.api.dependencies import (
    configure_container,
    create_project_brain_repository,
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
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.infrastructure.repositories import (
    InMemoryProjectBrainRepository,
    SqliteProjectBrainRepository,
)
from shared.di import Container


def test_configure_container_registers_repository_adapter() -> None:
    container = Container()
    configure_container(container)
    repository = container.resolve(ProjectBrainRepository)  # type: ignore[type-abstract]
    assert isinstance(repository, InMemoryProjectBrainRepository)


def test_configure_container_registers_all_use_cases() -> None:
    container = create_container()
    assert isinstance(container.resolve(CreateProjectBrainUseCase), CreateProjectBrainUseCase)
    assert isinstance(container.resolve(RegisterDocumentUseCase), RegisterDocumentUseCase)
    assert isinstance(container.resolve(RecordDecisionUseCase), RecordDecisionUseCase)
    assert isinstance(container.resolve(AdvanceWorkflowStageUseCase), AdvanceWorkflowStageUseCase)
    assert isinstance(container.resolve(AddConstraintUseCase), AddConstraintUseCase)
    assert isinstance(container.resolve(ScheduleMeetingUseCase), ScheduleMeetingUseCase)
    assert isinstance(container.resolve(CompleteTaskUseCase), CompleteTaskUseCase)


def test_use_cases_share_repository_instance() -> None:
    container = create_container()
    repository = container.resolve(ProjectBrainRepository)  # type: ignore[type-abstract]
    create_use_case = container.resolve(CreateProjectBrainUseCase)
    assert create_use_case._repository is repository


def test_create_app_attaches_container_to_state() -> None:
    app = create_app()
    assert isinstance(app.state.container, Container)
    repository = app.state.container.resolve(ProjectBrainRepository)  # type: ignore[type-abstract]
    assert isinstance(repository, InMemoryProjectBrainRepository)


def test_health_endpoint_still_works_with_container_wiring() -> None:
    client = TestClient(create_app())
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_dependency_providers_are_exported() -> None:
    from atlas.project_brain.api import dependencies

    assert callable(dependencies.get_project_brain_repository)
    assert callable(dependencies.get_create_project_brain_use_case)
    assert callable(dependencies.get_get_project_brain_use_case)
    assert callable(dependencies.get_register_document_use_case)
    assert callable(dependencies.get_record_decision_use_case)
    assert callable(dependencies.get_advance_workflow_stage_use_case)
    assert callable(dependencies.get_add_constraint_use_case)
    assert callable(dependencies.get_schedule_meeting_use_case)
    assert callable(dependencies.get_complete_task_use_case)


def test_create_project_brain_repository_defaults_to_memory(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.delenv("PE_REPOSITORY_ADAPTER", raising=False)
    repository = create_project_brain_repository()
    assert isinstance(repository, InMemoryProjectBrainRepository)


def test_create_project_brain_repository_selects_sqlite(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    database_path = tmp_path / "factory.db"
    monkeypatch.setenv("PE_REPOSITORY_ADAPTER", "sqlite")
    monkeypatch.setenv("SQLITE_DATABASE_PATH", str(database_path))
    repository = create_project_brain_repository()
    assert isinstance(repository, SqliteProjectBrainRepository)


def test_create_project_brain_repository_rejects_invalid_adapter(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PE_REPOSITORY_ADAPTER", "redis")
    with pytest.raises(ValueError, match="Invalid PE_REPOSITORY_ADAPTER"):
        create_project_brain_repository()


def test_create_project_brain_repository_postgres_requires_database_url(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setenv("PE_REPOSITORY_ADAPTER", "postgres")
    monkeypatch.delenv("DATABASE_URL", raising=False)
    with pytest.raises(ValueError, match="DATABASE_URL"):
        create_project_brain_repository()
