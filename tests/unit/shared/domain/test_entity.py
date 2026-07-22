"""Tests for Entity base."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.entity import Entity
from shared.domain.types import ProjectId, new_project_id


@dataclass(kw_only=True, slots=True, eq=False)
class SampleEntity(Entity[ProjectId]):
    name: str


def test_entities_are_equal_by_identity_only() -> None:
    project_id = new_project_id()
    first = SampleEntity(id=project_id, name="Alpha")
    second = SampleEntity(id=project_id, name="Beta")
    third = SampleEntity(id=new_project_id(), name="Alpha")

    assert first == second
    assert first != third


def test_entities_hash_by_type_and_id() -> None:
    project_id = new_project_id()
    first = SampleEntity(id=project_id, name="Alpha")
    second = SampleEntity(id=project_id, name="Beta")

    assert hash(first) == hash(second)
