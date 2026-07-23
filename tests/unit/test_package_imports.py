"""Verify all Sprint 0 packages import correctly."""

from __future__ import annotations

import importlib
import pkgutil

import pytest

ROOT_PACKAGES = [
    "shared",
    "platform",
    "atlas",
    "design_critic",
    "orion",
    "nexus",
    "lumen",
    "ai_gateway",
]

STANDARD_LAYERS = ("domain", "application", "infrastructure", "api")


def _discover_modules(root: str) -> list[str]:
    modules: list[str] = []
    root_module = importlib.import_module(root)
    if hasattr(root_module, "__path__"):
        for module_info in pkgutil.walk_packages(root_module.__path__, prefix=f"{root}."):
            modules.append(module_info.name)
    else:
        modules.append(root)
    return modules


@pytest.mark.parametrize("package", ROOT_PACKAGES)
def test_root_package_imports(package: str) -> None:
    module = importlib.import_module(package)
    assert module is not None


@pytest.mark.parametrize("package", ROOT_PACKAGES)
def test_all_subpackages_import(package: str) -> None:
    for module_name in _discover_modules(package):
        module = importlib.import_module(module_name)
        assert module is not None


def test_shared_di_container() -> None:
    from shared.di import Container

    class _Service:
        value = 42

    container = Container()
    container.register(_Service, _Service())
    resolved = container.resolve(_Service)
    assert resolved.value == 42


def test_shared_logging_configuration() -> None:
    from shared.infrastructure.logging import configure_logging, get_logger

    configure_logging("INFO")
    logger = get_logger("sprint0")
    assert logger.name == "pe_ai_studio.sprint0"


def test_platform_package_is_project_module() -> None:
    import platform

    assert platform.__file__ is not None
    assert "src/platform" in platform.__file__.replace("\\", "/")
