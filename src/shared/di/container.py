"""Minimal dependency injection container foundation."""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


class Container:
    """Simple service registry for dependency injection wiring."""

    def __init__(self) -> None:
        self._registry: dict[type[object], object] = {}

    def register(self, interface: type[T], implementation: T) -> None:
        """Register an implementation for an interface or abstract type."""
        self._registry[interface] = implementation

    def resolve(self, interface: type[T]) -> T:
        """Resolve a registered implementation."""
        try:
            implementation = self._registry[interface]
        except KeyError as exc:
            msg = f"No implementation registered for {interface!r}"
            raise KeyError(msg) from exc
        return implementation  # type: ignore[return-value]

    def clear(self) -> None:
        """Remove all registrations (useful in tests)."""
        self._registry.clear()
