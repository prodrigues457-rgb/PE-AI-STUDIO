"""Shared domain error hierarchy."""

from __future__ import annotations


class DomainError(Exception):
    """Base exception for all domain-layer failures."""

    def __init__(self, message: str) -> None:
        self.message = message
        super().__init__(message)


class DomainValidationError(DomainError):
    """Raised when domain input fails structural or semantic validation."""


class InvariantViolationError(DomainError):
    """Raised when an aggregate or entity invariant is violated."""


class BusinessRuleViolationError(DomainError):
    """Raised when an explicit domain business rule rejects an operation."""


class InvalidEntityIdError(DomainValidationError):
    """Raised when a branded entity identifier is empty or malformed."""
