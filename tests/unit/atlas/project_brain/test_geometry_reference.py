"""Tests for GeometryReference value object."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from atlas.project_brain.domain.value_objects.execution_engine import ExecutionEngine
from atlas.project_brain.domain.value_objects.geometry_reference import GeometryReference
from shared.domain.errors import DomainValidationError
from shared.domain.types import new_actor_id, new_geometry_id


def test_geometry_reference_stores_metadata_only() -> None:
    reference = GeometryReference(
        id=new_geometry_id(),
        execution_engine=ExecutionEngine.RHINO,
        artifact_ref="s3://artifacts/tower.3dm",
        version="v1",
        created_at=datetime(2026, 7, 22, tzinfo=UTC),
        created_by=new_actor_id(),
    )

    assert reference.execution_engine is ExecutionEngine.RHINO
    assert reference.artifact_ref == "s3://artifacts/tower.3dm"


def test_geometry_reference_rejects_blank_artifact_ref() -> None:
    with pytest.raises(DomainValidationError, match="artifact reference"):
        GeometryReference(
            id=new_geometry_id(),
            execution_engine=ExecutionEngine.REVIT,
            artifact_ref="   ",
            version="v1",
            created_at=datetime(2026, 7, 22, tzinfo=UTC),
            created_by=new_actor_id(),
        )


def test_geometry_reference_normalizes_fields() -> None:
    reference = GeometryReference(
        id=new_geometry_id(),
        execution_engine=ExecutionEngine.BLENDER,
        artifact_ref="  models/pavilion.blend  ",
        version="  2.0  ",
        created_at=datetime(2026, 7, 22, tzinfo=UTC),
        created_by=new_actor_id(),
    )

    assert reference.artifact_ref == "models/pavilion.blend"
    assert reference.version == "2.0"
