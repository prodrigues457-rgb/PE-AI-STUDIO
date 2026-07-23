"""Global API exception handlers."""

from __future__ import annotations

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

from atlas.project_brain.api.models.responses import ErrorDetail, ErrorResponse
from shared.domain.errors import (
    BusinessRuleViolationError,
    DomainValidationError,
    InvariantViolationError,
)


def _error_payload(
    *,
    error: str,
    message: str,
    details: list[ErrorDetail] | None = None,
) -> dict[str, object]:
    return ErrorResponse(error=error, message=message, details=details).model_dump(mode="json")


async def handle_domain_validation_error(
    _request: Request,
    exc: DomainValidationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content=_error_payload(error="bad_request", message=exc.message),
    )


async def handle_invariant_violation_error(
    _request: Request,
    exc: InvariantViolationError,
) -> JSONResponse:
    if "not found" in exc.message.lower():
        return JSONResponse(
            status_code=404,
            content=_error_payload(error="not_found", message=exc.message),
        )
    return JSONResponse(
        status_code=400,
        content=_error_payload(error="bad_request", message=exc.message),
    )


async def handle_business_rule_violation_error(
    _request: Request,
    exc: BusinessRuleViolationError,
) -> JSONResponse:
    return JSONResponse(
        status_code=400,
        content=_error_payload(error="bad_request", message=exc.message),
    )


async def handle_request_validation_error(
    _request: Request,
    exc: RequestValidationError,
) -> JSONResponse:
    details = [
        ErrorDetail(loc=list(error["loc"]), msg=str(error["msg"]), type=str(error["type"]))
        for error in exc.errors()
    ]
    return JSONResponse(
        status_code=422,
        content=_error_payload(
            error="validation_error",
            message="Request validation failed",
            details=details,
        ),
    )


async def handle_unexpected_error(
    _request: Request,
    _exc: Exception,
) -> JSONResponse:
    return JSONResponse(
        status_code=500,
        content=_error_payload(
            error="internal_server_error",
            message="An unexpected error occurred",
        ),
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Attach domain and HTTP exception handlers to the application."""
    app.add_exception_handler(DomainValidationError, handle_domain_validation_error)  # type: ignore[arg-type]
    app.add_exception_handler(InvariantViolationError, handle_invariant_violation_error)  # type: ignore[arg-type]
    app.add_exception_handler(BusinessRuleViolationError, handle_business_rule_violation_error)  # type: ignore[arg-type]
    app.add_exception_handler(RequestValidationError, handle_request_validation_error)  # type: ignore[arg-type]
    app.add_exception_handler(Exception, handle_unexpected_error)
