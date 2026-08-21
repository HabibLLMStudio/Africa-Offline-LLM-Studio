"""
Local LLM Studio V2
API Request Models

Defines validated request schemas used by the
FastAPI V2 API layer.
"""

from __future__ import annotations

from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    """
    Request model for the V2 chat endpoint.
    """

    message: str = Field(
        ...,
        min_length=1,
        description="User message to send to the AI system.",
    )

    model: str | None = Field(
        default=None,
        min_length=1,
        description="Optional local model name.",
    )