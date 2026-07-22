"""Tests for branded identifiers."""

from __future__ import annotations

from uuid import UUID

import pytest

from shared.domain.errors import InvalidEntityIdError
from shared.domain.types import (
    ActorId,
    DecisionId,
    ProjectId,
    new_actor_id,
    new_project_id,
)


def test_branded_ids_normalize_whitespace() -> None:
    project_id = ProjectId(value="  abc-123  ")
    assert str(project_id) == "abc-123"


def test_branded_ids_reject_empty_values() -> None:
    with pytest.raises(InvalidEntityIdError):
        ProjectId(value="   ")


def test_branded_id_types_are_distinct() -> None:
    value = "550e8400-e29b-41d4-a716-446655440000"
    project_id = ProjectId(value=value)
    decision_id = DecisionId(value=value)

    assert project_id.value == decision_id.value
    assert type(project_id) is ProjectId
    assert type(decision_id) is DecisionId


def test_new_project_id_generates_uuid_string() -> None:
    project_id = new_project_id()
    parsed = UUID(str(project_id))
    assert str(parsed) == str(project_id)


def test_branded_id_from_uuid_factory() -> None:
    identifier = UUID("6ba7b810-9dad-11d1-80b4-00c04fd430c8")
    actor_id = ActorId.from_uuid(identifier)
    assert actor_id.value == str(identifier)


@pytest.mark.parametrize(
    "factory",
    [new_project_id, new_actor_id],
)
def test_id_factories_accept_explicit_uuid(factory: object) -> None:
    identifier = UUID("550e8400-e29b-41d4-a716-446655440000")
    branded = factory(identifier)  # type: ignore[operator]
    assert str(branded) == str(identifier)
