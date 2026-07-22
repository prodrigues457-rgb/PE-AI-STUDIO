"""Shared domain errors."""

from shared.domain.errors.base import (
    BusinessRuleViolationError,
    DomainError,
    DomainValidationError,
    InvalidEntityIdError,
    InvariantViolationError,
)

__all__ = [
    "BusinessRuleViolationError",
    "DomainError",
    "DomainValidationError",
    "InvalidEntityIdError",
    "InvariantViolationError",
]
