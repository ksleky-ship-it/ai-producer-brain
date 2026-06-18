"""Logging configuration."""

import json
import logging
import logging.config
from pathlib import Path
from typing import Any, Dict

import structlog

from src.config.settings import get_settings


def configure_logging() -> None:
    """Configure logging for the application."""
    settings = get_settings()

    # Create logs directory if it doesn't exist
    log_dir = Path(settings.logging.file).parent
    log_dir.mkdir(parents=True, exist_ok=True)

    # Standard library logging configuration
    logging_config: Dict[str, Any] = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
            },
            "json": {
                "()": "pythonjsonlogger.jsonlogger.JsonFormatter",
                "fmt": "%(timestamp)s %(level)s %(name)s %(message)s",
            },
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": settings.logging.level,
                "formatter": "json" if settings.logging.format == "json" else "standard",
                "stream": "ext://sys.stdout",
            },
            "file": {
                "class": "logging.handlers.RotatingFileHandler",
                "level": settings.logging.level,
                "formatter": "json" if settings.logging.format == "json" else "standard",
                "filename": settings.logging.file,
                "maxBytes": settings.logging.max_bytes,
                "backupCount": settings.logging.backup_count,
            },
        },
        "root": {
            "level": settings.logging.level,
            "handlers": ["console", "file"],
        },
        "loggers": {
            "uvicorn": {"level": "INFO"},
            "sqlalchemy": {"level": "WARNING"},
            "pika": {"level": "WARNING"},
        },
    }

    logging.config.dictConfig(logging_config)

    # Configure structlog
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.processors.format_exc_info,
            structlog.processors.UnicodeDecoder(),
            structlog.processors.JSONRenderer(),
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        cache_logger_on_first_use=True,
    )


def get_logger(name: str) -> logging.Logger:
    """Get logger instance.

    Args:
        name: Logger name

    Returns:
        Logger instance
    """
    return logging.getLogger(name)
