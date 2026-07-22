"""Logging configuration for PE AI Studio."""

from __future__ import annotations

import logging
import sys
from typing import Literal

LogLevel = Literal["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]

DEFAULT_LOG_FORMAT = (
    "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s"
)
DEFAULT_DATE_FORMAT = "%Y-%m-%dT%H:%M:%S%z"


def configure_logging(level: LogLevel = "INFO") -> None:
    """Configure root logging for the application."""
    root_logger = logging.getLogger()
    root_logger.handlers.clear()

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(
        logging.Formatter(fmt=DEFAULT_LOG_FORMAT, datefmt=DEFAULT_DATE_FORMAT)
    )

    root_logger.addHandler(handler)
    root_logger.setLevel(level)

    logging.getLogger("pe_ai_studio").setLevel(level)


def get_logger(name: str) -> logging.Logger:
    """Return a namespaced logger under the pe_ai_studio hierarchy."""
    if name.startswith("pe_ai_studio."):
        return logging.getLogger(name)
    return logging.getLogger(f"pe_ai_studio.{name}")
