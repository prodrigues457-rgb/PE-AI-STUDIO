"""GetProjectBrainUseCase tests."""

from __future__ import annotations

import pytest

from atlas.project_brain.application.commands.create_project_brain import CreateProjectBrainCommand
from atlas.project_brain.application.queries.get_project_brain import GetProjectBrainByIdQuery
from atlas.project_brain.application.use_cases.create_project_brain import CreateProjectBrainUseCase
from atlas.project_brain.application.use_cases.get_project_brain import GetProjectBrainUseCase
from atlas.project_brain.infrastructure.repositories import InMemoryProjectBrainRepository
from shared.domain.errors import InvariantViolationError
from shared.domain.types import ActorId, ProjectId, new_project_id


def test_get_project_brain_use_case_returns_dto() -> None:
    repository = InMemoryProjectBrainRepository()
    create_use_case = CreateProjectBrainUseCase(repository)
    get_use_case = GetProjectBrainUseCase(repository)
    created = create_use_case.execute(
        CreateProjectBrainCommand(
            project_name="Harbor Tower",
            client_name="Acme Corp",
            created_by=ActorId(value="architect-001"),
        )
    )
    loaded = get_use_case.execute(GetProjectBrainByIdQuery(project_id=ProjectId(value=created.id)))
    assert loaded.id == created.id
    assert loaded.project_name == "Harbor Tower"


def test_get_project_brain_use_case_raises_when_missing() -> None:
    repository = InMemoryProjectBrainRepository()
    get_use_case = GetProjectBrainUseCase(repository)
    with pytest.raises(InvariantViolationError, match="not found"):
        get_use_case.execute(GetProjectBrainByIdQuery(project_id=new_project_id()))
