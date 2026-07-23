"""Architecture smoke tests for shared domain kernel."""

from __future__ import annotations

import importlib
import pkgutil

FORBIDDEN_PREFIXES = (
    "shared.infrastructure",
    "shared.di",
    "ai_gateway",
    "bootstrap",
)


def test_shared_domain_public_api_exports() -> None:
    from shared.domain import (
        AggregateRoot,
        DomainEvent,
        Entity,
        ProjectId,
        ValueObject,
    )

    assert AggregateRoot is not None
    assert DomainEvent is not None
    assert Entity is not None
    assert ProjectId is not None
    assert ValueObject is not None


def test_shared_domain_modules_do_not_import_infrastructure() -> None:
    modules = [
        "shared.domain",
        "shared.domain.aggregate_root",
        "shared.domain.entity",
        "shared.domain.value_object",
        "shared.domain.events.base",
        "shared.domain.errors.base",
        "shared.domain.types.ids",
        "shared.domain.types.branded_id",
    ]
    for module_name in modules:
        module = importlib.import_module(module_name)
        source_path = getattr(module, "__file__", "")
        assert source_path.endswith(".py")

    domain = importlib.import_module("shared.domain")
    for info in pkgutil.walk_packages(domain.__path__, prefix="shared.domain."):
        module = importlib.import_module(info.name)
        module_file = getattr(module, "__file__", "") or ""
        for forbidden in FORBIDDEN_PREFIXES:
            assert forbidden not in module_file
