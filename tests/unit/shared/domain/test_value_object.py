"""Tests for ValueObject base."""

from __future__ import annotations

from dataclasses import dataclass

from shared.domain.value_object import ValueObject


@dataclass(frozen=True, slots=True, kw_only=True)
class SampleAmount(ValueObject):
    amount: int
    currency: str


def test_value_objects_are_equal_by_structure() -> None:
    first = SampleAmount(amount=100, currency="USD")
    second = SampleAmount(amount=100, currency="USD")
    third = SampleAmount(amount=200, currency="USD")

    assert first == second
    assert first != third
    assert hash(first) == hash(second)


def test_value_objects_are_immutable() -> None:
    sample = SampleAmount(amount=1, currency="EUR")
    try:
        sample.amount = 2  # type: ignore[misc]
        raised = False
    except AttributeError:
        raised = True
    assert raised
