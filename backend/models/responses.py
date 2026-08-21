"""
Local LLM Studio
Standard Response Helpers

Provides framework-independent helpers for constructing
consistent success and error responses throughout the
application.

These helpers may be used by:
    - FastAPI endpoints
    - AI engines
    - LLM connectors
    - RAG services
    - Programming handlers
    - Mathematics engines
    - Translation services
    - General Q&A services
"""

from __future__ import annotations

from typing import Any


def success_response(
    response: str,
    source: str = "llm",
    **extra: Any,
) -> dict[str, Any]:
    """
    Create a standardized successful response.

    Args:
        response: Response content returned to the caller.
        source: Component that produced the response.
        **extra: Additional response metadata.

    Returns:
        A dictionary containing the standardized success
        response and any additional metadata.
    """

    result: dict[str, Any] = {
        "status": "success",
        "response": response,
        "source": source,
    }

    result.update(extra)

    return result


def error_response(
    message: str,
    source: str = "system",
    **extra: Any,
) -> dict[str, Any]:
    """
    Create a standardized error response.

    Args:
        message: Human-readable error message.
        source: Component that generated the error.
        **extra: Additional error metadata.

    Returns:
        A dictionary containing the standardized error
        response and any additional metadata.
    """

    result: dict[str, Any] = {
        "status": "error",
        "response": message,
        "source": source,
    }

    result.update(extra)

    return result