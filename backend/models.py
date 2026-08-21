"""
==========================================================
Local LLM Studio — Data Models & Schemas

Author: Habib Aliyu Yunus
Description: Pydantic request/response structures.
==========================================================
"""

from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class ChatPayload(BaseModel):
    model: str = Field(..., description="Target LLM model name (e.g., llama3, mistral)")
    prompt: str = Field(..., description="User prompt or equation string")
    system: Optional[str] = Field(None, description="Custom system prompt override")
    options: Optional[Dict[str, Any]] = Field(None, description="Generation parameters (temperature, top_p)")
    stream: Optional[bool] = Field(False, description="Enable streaming responses")


class StatusResponse(BaseModel):
    status: str
    engine: str


class ChatResponse(BaseModel):
    source: str = Field(..., description="Origin engine handling request: 'sympy' or 'ollama'")
    response: str = Field(..., description="Cleaned, LaTeX-formatted markdown response")