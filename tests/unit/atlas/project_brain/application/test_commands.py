"""Command validation tests."""

from __future__ import annotations

import pytest

from atlas.project_brain.application.commands import (
    AddConstraintCommand,
    CreateProjectBrainCommand,
    ScheduleMeetingCommand,
    SourceReferenceInput,
)
from atlas.project_brain.domain.value_objects.constraint_category import ConstraintCategory
from atlas.project_brain.domain.value_objects.constraint_severity import ConstraintSeverity
from shared.domain.errors import DomainValidationError
from shared.domain.types import new_actor_id


def test_create_project_brain_command_rejects_empty_name() -> None:
    with pytest.raises(DomainValidationError, match="project_name"):
        CreateProjectBrainCommand(
            project_name="  ",
            client_name="Acme",
            created_by=new_actor_id(),
        )


def test_add_constraint_command_requires_source_references() -> None:
    with pytest.raises(DomainValidationError, match="source reference"):
        AddConstraintCommand(
            project_id=__import__(
                "shared.domain.types", fromlist=["new_project_id"]
            ).new_project_id(),
            description="Height limit",
            category=ConstraintCategory.TECHNICAL,
            severity=ConstraintSeverity.HARD,
            source_references=(),
            recorded_by=new_actor_id(),
        )


def test_schedule_meeting_command_requires_participants() -> None:
    from datetime import UTC, datetime

    from shared.domain.types import new_project_id

    with pytest.raises(DomainValidationError, match="participant"):
        ScheduleMeetingCommand(
            project_id=new_project_id(),
            held_at=datetime(2026, 7, 22, tzinfo=UTC),
            participants=(),
            summary="Sync",
        )


def test_source_reference_input_requires_document_or_label() -> None:
    with pytest.raises(DomainValidationError):
        SourceReferenceInput()


def test_get_project_brain_by_id_query() -> None:
    from atlas.project_brain.application.queries import GetProjectBrainByIdQuery
    from shared.domain.types import new_project_id

    project_id = new_project_id()
    query = GetProjectBrainByIdQuery(project_id=project_id)
    assert query.project_id == project_id
