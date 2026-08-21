"""
==========================================================
Local LLM Studio — Schemas & Data Models

Author: Habib Aliyu Yunus
Description: Production Pydantic models for API request 
             payloads, engine responses, and localized 
             configuration handling.
==========================================================
"""

from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class ChatPayload(BaseModel):
    """
    API payload model for processing chat queries, symbolic math solving,
    programming breakdowns, and multilingual translations.
    """

    model: str = Field(
        ..., 
        description="Target LLM model name (e.g., qwen2-math, llama3, mistral)"
    )
    prompt: str = Field(
        ..., 
        description="User query, programming concept, or mathematical equation string"
    )
    language: Optional[str] = Field(
        "English", 
        description="Target output language for localization (e.g., English, Hausa, Yoruba, Igbo, Pidgin, Swahili)"
    )
    mode: Optional[str] = Field(
        "general", 
        description="Operation mode: 'general', 'code_breakdown', or 'math'"
    )
    system: Optional[str] = Field(
        None, 
        description="Custom system prompt override to steer LLM behavior"
    )
    options: Optional[Dict[str, Any]] = Field(
        None, 
        description="Generation parameters passed to the local inference engine (e.g., temperature, top_p)"
    )
    stream: Optional[bool] = Field(
        False, 
        description="Enable streaming responses if supported by the frontend client"
    )


class StatusResponse(BaseModel):
    """
    Schema for server health and active engine connectivity status.
    """

    status: str = Field(..., description="Server health status (e.g., 'online', 'ready')")
    engine: str = Field(..., description="Active backend framework (e.g., 'FastAPI + Ollama + SymPy')")


class ChatResponse(BaseModel):
    """
    Unified API response schema returned to the frontend.
    """

    source: str = Field(
        ..., 
        description="Origin execution engine: 'sympy' for deterministic math or 'ollama' for LLM generation"
    )
    response: str = Field(
        ..., 
        description="Formatted output in clean Markdown/LaTeX standard"
    )