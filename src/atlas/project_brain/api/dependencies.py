"""Dependency injection providers and composition root wiring."""

from __future__ import annotations

import os
from pathlib import Path
from typing import Annotated

from fastapi import Depends, Request

from atlas.project_brain.application.use_cases import (
    AddConstraintUseCase,
    AdvanceWorkflowStageUseCase,
    CompleteTaskUseCase,
    CreateProjectBrainUseCase,
    GetProjectBrainUseCase,
    RecordDecisionUseCase,
    RegisterDocumentUseCase,
    ScheduleMeetingUseCase,
)
from atlas.project_brain.domain.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.infrastructure.persistence.base import DEFAULT_SQLITE_PATH
from atlas.project_brain.infrastructure.repositories.in_memory_project_brain_repository import (
    InMemoryProjectBrainRepository,
)
from atlas.project_brain.infrastructure.repositories.postgres_project_brain_repository import (
    PostgresProjectBrainRepository,
)
from atlas.project_brain.infrastructure.repositories.sqlite_project_brain_repository import (
    SqliteProjectBrainRepository,
)
from shared.di import Container

_VALID_ADAPTERS = frozenset({"memory", "sqlite", "postgres"})


def create_project_brain_repository() -> ProjectBrainRepository:
    """Build the configured Project Brain repository adapter from environment."""
    adapter = os.environ.get("PE_REPOSITORY_ADAPTER", "memory").strip().lower()
    if adapter not in _VALID_ADAPTERS:
        msg = (
            f"Invalid PE_REPOSITORY_ADAPTER '{adapter}'. "
            f"Expected one of: {', '.join(sorted(_VALID_ADAPTERS))}"
        )
        raise ValueError(msg)
    if adapter == "memory":
        return InMemoryProjectBrainRepository()
    if adapter == "sqlite":
        sqlite_path = os.environ.get("SQLITE_DATABASE_PATH", str(DEFAULT_SQLITE_PATH))
        return SqliteProjectBrainRepository(database_path=Path(sqlite_path))
    database_url = os.environ.get("DATABASE_URL")
    if not database_url:
        msg = "DATABASE_URL is required when PE_REPOSITORY_ADAPTER=postgres"
        raise ValueError(msg)
    return PostgresProjectBrainRepository(database_url=database_url)


def configure_container(container: Container) -> None:
    """Register Project Brain ports, adapters, and use cases."""
    repository = create_project_brain_repository()
    container.register(ProjectBrainRepository, repository)  # type: ignore[type-abstract]
    container.register(CreateProjectBrainUseCase, CreateProjectBrainUseCase(repository))
    container.register(GetProjectBrainUseCase, GetProjectBrainUseCase(repository))
    container.register(RegisterDocumentUseCase, RegisterDocumentUseCase(repository))
    container.register(RecordDecisionUseCase, RecordDecisionUseCase(repository))
    container.register(AdvanceWorkflowStageUseCase, AdvanceWorkflowStageUseCase(repository))
    container.register(AddConstraintUseCase, AddConstraintUseCase(repository))
    container.register(ScheduleMeetingUseCase, ScheduleMeetingUseCase(repository))
    container.register(CompleteTaskUseCase, CompleteTaskUseCase(repository))


def create_container() -> Container:
    """Build a container with default Project Brain wiring."""
    container = Container()
    configure_container(container)
    return container


def get_container(request: Request) -> Container:
    """Resolve the application container from FastAPI state."""
    container = request.app.state.container
    if not isinstance(container, Container):
        msg = "Application container is not configured"
        raise RuntimeError(msg)
    return container


def get_project_brain_repository(
    container: Annotated[Container, Depends(get_container)],
) -> ProjectBrainRepository:
    """Provide the Project Brain repository port."""
    return container.resolve(ProjectBrainRepository)  # type: ignore[type-abstract]


def get_create_project_brain_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> CreateProjectBrainUseCase:
    """Provide CreateProjectBrainUseCase."""
    return container.resolve(CreateProjectBrainUseCase)


def get_get_project_brain_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> GetProjectBrainUseCase:
    """Provide GetProjectBrainUseCase."""
    return container.resolve(GetProjectBrainUseCase)


def get_register_document_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> RegisterDocumentUseCase:
    """Provide RegisterDocumentUseCase."""
    return container.resolve(RegisterDocumentUseCase)


def get_record_decision_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> RecordDecisionUseCase:
    """Provide RecordDecisionUseCase."""
    return container.resolve(RecordDecisionUseCase)


def get_advance_workflow_stage_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> AdvanceWorkflowStageUseCase:
    """Provide AdvanceWorkflowStageUseCase."""
    return container.resolve(AdvanceWorkflowStageUseCase)


def get_add_constraint_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> AddConstraintUseCase:
    """Provide AddConstraintUseCase."""
    return container.resolve(AddConstraintUseCase)


def get_schedule_meeting_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> ScheduleMeetingUseCase:
    """Provide ScheduleMeetingUseCase."""
    return container.resolve(ScheduleMeetingUseCase)


def get_complete_task_use_case(
    container: Annotated[Container, Depends(get_container)],
) -> CompleteTaskUseCase:
    """Provide CompleteTaskUseCase."""
    return container.resolve(CompleteTaskUseCase)
