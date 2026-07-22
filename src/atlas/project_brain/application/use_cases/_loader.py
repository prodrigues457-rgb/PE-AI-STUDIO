"""Shared aggregate loading for use cases."""

from __future__ import annotations

from atlas.project_brain.application.ports.project_brain_repository import ProjectBrainRepository
from atlas.project_brain.domain.entities.project_brain import ProjectBrain
from shared.domain.errors import InvariantViolationError
from shared.domain.types import ProjectId


def load_project_brain(
    repository: ProjectBrainRepository,
    project_id: ProjectId,
) -> ProjectBrain:
    aggregate = repository.get_by_id(project_id)
    if aggregate is None:
        msg = f"Project Brain {project_id} not found"
        raise InvariantViolationError(msg)
    return aggregate
