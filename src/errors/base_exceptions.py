"""Base exception classes for AI Producer Brain."""

from typing import Any, Dict, Optional


class ProducerBrainException(Exception):
    """Base exception for all AI Producer Brain errors."""

    def __init__(
        self,
        message: str,
        error_code: str = "UNKNOWN_ERROR",
        details: Optional[Dict[str, Any]] = None,
    ):
        """Initialize exception.

        Args:
            message: Error message
            error_code: Unique error code
            details: Additional error details
        """
        self.message = message
        self.error_code = error_code
        self.details = details or {}
        super().__init__(self.message)

    def to_dict(self) -> Dict[str, Any]:
        """Convert exception to dictionary.

        Returns:
            Dictionary representation of exception
        """
        return {
            "error_code": self.error_code,
            "message": self.message,
            "details": self.details,
        }


class ValidationException(ProducerBrainException):
    """Raised when input validation fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize validation exception."""
        super().__init__(message, "VALIDATION_ERROR", details)


class ConfigurationException(ProducerBrainException):
    """Raised when configuration is invalid."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize configuration exception."""
        super().__init__(message, "CONFIG_ERROR", details)


class ServiceException(ProducerBrainException):
    """Base exception for service-related errors."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize service exception."""
        super().__init__(message, "SERVICE_ERROR", details)


class DatabaseException(ServiceException):
    """Raised when database operations fail."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize database exception."""
        super().__init__(message, details)
        self.error_code = "DATABASE_ERROR"


class CacheException(ServiceException):
    """Raised when cache operations fail."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize cache exception."""
        super().__init__(message, details)
        self.error_code = "CACHE_ERROR"


class MessageQueueException(ServiceException):
    """Raised when message queue operations fail."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize message queue exception."""
        super().__init__(message, details)
        self.error_code = "QUEUE_ERROR"


class AudioProcessingException(ProducerBrainException):
    """Raised when audio processing fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize audio processing exception."""
        super().__init__(message, "AUDIO_ERROR", details)


class LLMException(ServiceException):
    """Raised when LLM service fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize LLM exception."""
        super().__init__(message, details)
        self.error_code = "LLM_ERROR"


class RAGException(ServiceException):
    """Raised when RAG service fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize RAG exception."""
        super().__init__(message, details)
        self.error_code = "RAG_ERROR"


class AgentException(ProducerBrainException):
    """Base exception for agent-related errors."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize agent exception."""
        super().__init__(message, "AGENT_ERROR", details)


class AgentExecutionException(AgentException):
    """Raised when agent execution fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize agent execution exception."""
        super().__init__(message, details)
        self.error_code = "AGENT_EXECUTION_ERROR"


class TaskException(ProducerBrainException):
    """Base exception for task-related errors."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize task exception."""
        super().__init__(message, "TASK_ERROR", details)


class TaskTimeoutException(TaskException):
    """Raised when task execution times out."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize task timeout exception."""
        super().__init__(message, details)
        self.error_code = "TASK_TIMEOUT"


class ResourceException(ProducerBrainException):
    """Raised when resource allocation fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize resource exception."""
        super().__init__(message, "RESOURCE_ERROR", details)


class NotFoundException(ProducerBrainException):
    """Raised when requested resource is not found."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize not found exception."""
        super().__init__(message, "NOT_FOUND", details)


class AuthenticationException(ProducerBrainException):
    """Raised when authentication fails."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize authentication exception."""
        super().__init__(message, "AUTH_ERROR", details)


class PermissionException(ProducerBrainException):
    """Raised when user lacks required permissions."""

    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        """Initialize permission exception."""
        super().__init__(message, "PERMISSION_DENIED", details)
