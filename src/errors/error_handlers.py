"""Error handlers and middleware for exception handling."""

import logging
from typing import Callable, Optional

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from src.errors.base_exceptions import ProducerBrainException

logger = logging.getLogger(__name__)


class ErrorResponse:
    """Standardized error response format."""

    def __init__(
        self,
        error_code: str,
        message: str,
        status_code: int = 500,
        details: Optional[dict] = None,
    ):
        """Initialize error response.

        Args:
            error_code: Error code identifier
            message: Human-readable error message
            status_code: HTTP status code
            details: Additional error details
        """
        self.error_code = error_code
        self.message = message
        self.status_code = status_code
        self.details = details or {}

    def to_dict(self) -> dict:
        """Convert to dictionary.

        Returns:
            Dictionary representation of error response
        """
        return {
            "error": {
                "code": self.error_code,
                "message": self.message,
                "details": self.details,
            }
        }


def register_exception_handlers(app: FastAPI) -> None:
    """Register exception handlers with FastAPI app.

    Args:
        app: FastAPI application instance
    """

    @app.exception_handler(ProducerBrainException)
    async def producer_brain_exception_handler(
        request: Request, exc: ProducerBrainException
    ) -> JSONResponse:
        """Handle ProducerBrainException.

        Args:
            request: HTTP request
            exc: Exception instance

        Returns:
            JSON response with error details
        """
        logger.error(
            f"ProducerBrainException: {exc.error_code} - {exc.message}",
            extra={"details": exc.details},
        )

        status_code_map = {
            "VALIDATION_ERROR": status.HTTP_422_UNPROCESSABLE_ENTITY,
            "NOT_FOUND": status.HTTP_404_NOT_FOUND,
            "AUTH_ERROR": status.HTTP_401_UNAUTHORIZED,
            "PERMISSION_DENIED": status.HTTP_403_FORBIDDEN,
            "RESOURCE_ERROR": status.HTTP_507_INSUFFICIENT_STORAGE,
        }

        http_status = status_code_map.get(exc.error_code, status.HTTP_500_INTERNAL_SERVER_ERROR)

        error_response = ErrorResponse(
            error_code=exc.error_code,
            message=exc.message,
            status_code=http_status,
            details=exc.details,
        )

        return JSONResponse(
            status_code=http_status,
            content=error_response.to_dict(),
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        """Handle general exceptions.

        Args:
            request: HTTP request
            exc: Exception instance

        Returns:
            JSON response with error details
        """
        logger.exception(f"Unhandled exception: {str(exc)}")

        error_response = ErrorResponse(
            error_code="INTERNAL_SERVER_ERROR",
            message="An unexpected error occurred",
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        )

        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=error_response.to_dict(),
        )


def error_handler(func: Callable) -> Callable:
    """Decorator for error handling in functions.

    Args:
        func: Function to wrap

    Returns:
        Wrapped function with error handling
    """

    async def async_wrapper(*args, **kwargs):
        """Async wrapper with error handling."""
        try:
            return await func(*args, **kwargs)
        except ProducerBrainException:
            raise
        except Exception as e:
            logger.exception(f"Error in {func.__name__}: {str(e)}")
            raise ProducerBrainException(
                f"Error in {func.__name__}",
                "INTERNAL_ERROR",
                {"original_error": str(e)},
            )

    def sync_wrapper(*args, **kwargs):
        """Sync wrapper with error handling."""
        try:
            return func(*args, **kwargs)
        except ProducerBrainException:
            raise
        except Exception as e:
            logger.exception(f"Error in {func.__name__}: {str(e)}")
            raise ProducerBrainException(
                f"Error in {func.__name__}",
                "INTERNAL_ERROR",
                {"original_error": str(e)},
            )

    import inspect

    if inspect.iscoroutinefunction(func):
        return async_wrapper
    else:
        return sync_wrapper
