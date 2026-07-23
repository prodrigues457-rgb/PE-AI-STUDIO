"""Tests for domain error hierarchy."""

from __future__ import annotations

import pytest

from shared.domain.errors import (
    BusinessRuleViolationError,
    DomainError,
    DomainValidationError,
    InvalidEntityIdError,
    InvariantViolationError,
)


def test_domain_error_hierarchy() -> None:
    assert issubclass(DomainValidationError, DomainError)
    assert issubclass(InvariantViolationError, DomainError)
    assert issubclass(BusinessRuleViolationError, DomainError)
    assert issubclass(InvalidEntityIdError, DomainValidationError)


def test_domain_error_exposes_message() -> None:
    error = InvariantViolationError("workflow blocked")
    assert str(error) == "workflow blocked"
    assert error.message == "workflow blocked"


def test_invalid_entity_id_error_is_caught_as_validation_error() -> None:
    with pytest.raises(DomainValidationError):
        raise InvalidEntityIdError("missing id")
