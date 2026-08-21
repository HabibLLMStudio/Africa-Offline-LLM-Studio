"""
Local LLM Studio
Health API

Provides health and service-status endpoints for the
Local LLM Studio backend.
"""

from fastapi import APIRouter

from backend.config.settings import APP_NAME, APP_VERSION


router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


@router.get(
    "",
    summary="Check application health",
    response_description="Current application health status",
)
def health() -> dict[str, str]:
    """
    Return the current health status of the application.

    This endpoint verifies that the FastAPI backend is
    running and responding. It does not verify Ollama or
    the availability of a local model.
    """

    return {
        "status": "healthy",
        "service": APP_NAME,
        "version": APP_VERSION,
        "mode": "offline-first",
    }