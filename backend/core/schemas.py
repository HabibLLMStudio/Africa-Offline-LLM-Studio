"""
=========================================================
Africa Offline AI Studio

API & Core Request/Response Schemas

Author:
Habib Aliyu Yunus
=========================================================
"""

from typing import Any, Dict, Optional
from pydantic import BaseModel, Field
from config.enums import Level, ResponseType, Subject


class AIRequestSchema(BaseModel):
    question: str = Field(..., min_length=1, description="Raw user query")
    intent: str = Field(default="chat")
    subject: Subject = Field(default=Subject.GENERAL)
    level: Level = Field(default=Level.GENERAL)
    context: Dict[str, Any] = Field(default_factory=dict)


class AIResponseSchema(BaseModel):
    success: bool
    response_type: ResponseType
    engine: str
    message: str = ""
    answer: str = ""
    data: Optional[Any] = None
    execution_time: float = 0.0