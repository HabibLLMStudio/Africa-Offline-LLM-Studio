"""
=========================================================
Africa Offline AI Studio

Custom Exception Hierarchy

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized, enterprise-grade exception hierarchy for fine-grained
error handling, logging, and debugging across all layers:
detectors, router, engines, RAG knowledge base, and response builders.
=========================================================
"""

from typing import Any, Dict, Optional


# =========================================================
# STANDARDIZED ERROR CODES
# =========================================================

ERROR_VALIDATION = 400
ERROR_DETECTOR = 420
ERROR_ROUTER = 430
ERROR_RESPONSE_BUILDER = 440
ERROR_KNOWLEDGE_BASE = 450
ERROR_CONFIG = 460
ERROR_ENGINE = 500
ERROR_MODEL = 510
ERROR_MEMORY = 520


# =========================================================
# ROOT EXCEPTION
# =========================================================

class AIStudioError(Exception):
    """
    Root exception for Africa Offline AI Studio.

    Attributes
    ----------
    message : str
        Human-readable error explanation.
    error_code : int
        Numerical status or standard HTTP/RPC error code.
    details : Dict[str, Any]
        Contextual metadata key-value pairs for logging and diagnostics.
    """

    def __init__(
        self,
        message: str,
        error_code: int = ERROR_ENGINE,
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message)
        self.message: str = message
        self.error_code: int = error_code
        self.details: Dict[str, Any] = details or {}

    def __str__(self) -> str:
        return self.message

    def to_dict(self) -> Dict[str, Any]:
        """Serializes exception information into a standard dictionary."""
        return {
            "error": self.__class__.__name__,
            "message": self.message,
            "error_code": self.error_code,
            "details": self.details,
        }


# =========================================================
# VALIDATION ERRORS
# =========================================================

class ValidationError(AIStudioError):
    """Raised when an incoming AIRequest or configuration payload fails validation."""

    def __init__(
        self,
        message: str = "Invalid request payload.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_VALIDATION,
            details=details,
        )


# =========================================================
# DETECTOR ERRORS
# =========================================================

class DetectorError(AIStudioError):
    """Base exception for query analysis errors (intent, subject, language, or level)."""

    def __init__(
        self,
        message: str = "Language or metadata detection failed.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_DETECTOR,
            details=details,
        )


class LowConfidenceError(DetectorError):
    """Raised when detector confidence falls below the minimal routing threshold."""

    def __init__(
        self,
        message: str = "Detection confidence score is too low for routing.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


class UnsupportedLanguageError(DetectorError):
    """Raised when a user inputs an unsupported language or dialect."""

    def __init__(
        self,
        language: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"Language '{language}' is not currently supported."
        super().__init__(message=message, details=details)


class UnsupportedSubjectError(DetectorError):
    """Raised when a user query requests an unsupported subject domain."""

    def __init__(
        self,
        subject: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"Subject domain '{subject}' is not currently supported."
        super().__init__(message=message, details=details)


# =========================================================
# ROUTER ERRORS
# =========================================================

class RouterError(AIStudioError):
    """Base exception for query routing and dispatch failures."""

    def __init__(
        self,
        message: str = "Failed to route request to target engine.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_ROUTER,
            details=details,
        )


class EngineNotFoundError(RouterError):
    """Raised when no suitable engine is registered for the detected subject/intent."""

    def __init__(
        self,
        engine_name: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"Execution engine '{engine_name}' is not registered or supported."
        super().__init__(message=message, details=details)


class EngineRegistrationError(RouterError):
    """Raised when registering or mapping an execution engine fails."""

    def __init__(
        self,
        message: str = "Failed to register execution engine.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


class InvalidRouteError(RouterError):
    """Raised when a route condition evaluates to an invalid state."""

    def __init__(
        self,
        message: str = "Specified execution route is invalid or disabled.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


# =========================================================
# ENGINE ERRORS
# =========================================================

class EngineError(AIStudioError):
    """Base exception for failure during local model inference or engine execution."""

    def __init__(
        self,
        message: str = "Execution engine error occurred.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_ENGINE,
            details=details,
        )


class ModelInferenceError(EngineError):
    """Raised when offline GGUF/LLM backend inference fails or yields malformed output."""

    def __init__(
        self,
        message: str = "Local model inference failed.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            details=details,
        )
        self.error_code = ERROR_MODEL


class ResourceExhaustedError(EngineError):
    """Raised when system RAM/VRAM resources are insufficient to run the offline model."""

    def __init__(
        self,
        message: str = "Insufficient local memory (RAM/VRAM) to execute request.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            details=details,
        )
        self.error_code = ERROR_MEMORY


class UnsupportedModelError(EngineError):
    """Raised when an engine requests an uninstalled or missing GGUF model binary."""

    def __init__(
        self,
        model_name: str,
        details: Optional[Dict[str, Any]] = None,
    ):
        message = f"Offline GGUF model binary '{model_name}' was not found in storage."
        super().__init__(message=message, details=details)
        self.error_code = ERROR_MODEL


# =========================================================
# RESPONSE BUILDER ERRORS
# =========================================================

class ResponseBuilderError(AIStudioError):
    """Raised when formatting or assembling structured output fails in response_builder."""

    def __init__(
        self,
        message: str = "Failed to construct structured response payload.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_RESPONSE_BUILDER,
            details=details,
        )


# =========================================================
# KNOWLEDGE BASE & RAG ERRORS
# =========================================================

class KnowledgeBaseError(AIStudioError):
    """Base exception for vector database, embedding, and retrieval augmented generation errors."""

    def __init__(
        self,
        message: str = "Knowledge Base retrieval operation failed.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_KNOWLEDGE_BASE,
            details=details,
        )


class EmbeddingError(KnowledgeBaseError):
    """Raised when vector embedding generation fails for text chunks or queries."""

    def __init__(
        self,
        message: str = "Failed to generate vector embeddings.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


class VectorSearchError(KnowledgeBaseError):
    """Raised when similarity search fails inside the local vector store (FAISS/Chroma)."""

    def __init__(
        self,
        message: str = "Vector similarity search failed.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


class DocumentError(KnowledgeBaseError):
    """Raised when reading, parsing, or chunking local educational PDF/text documents fails."""

    def __init__(
        self,
        message: str = "Failed to parse or process source document.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(message=message, details=details)


# =========================================================
# CONFIGURATION ERRORS
# =========================================================

class ConfigurationError(AIStudioError):
    """Raised when environment variables or hardware configuration settings are invalid."""

    def __init__(
        self,
        message: str = "System configuration error encountered.",
        details: Optional[Dict[str, Any]] = None,
    ):
        super().__init__(
            message=message,
            error_code=ERROR_CONFIG,
            details=details,
        )