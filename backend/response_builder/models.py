"""
Africa Offline AI Studio - Response Builder Models

Pydantic schemas governing data contracts for all engine outputs.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List, Optional
import uuid
from pydantic import BaseModel, Field

from .enums import (
    EducationLevel,
    EngineType,
    Language,
    ResponseStatus,
    ResponseType,
    Subject,
)


class BaseResponse(BaseModel):
    """Base response payload inherited by all studio responses."""
    status: ResponseStatus
    type: ResponseType
    response_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    language: Language
    subject: Subject = Subject.GENERAL
    education_level: EducationLevel = EducationLevel.GENERAL
    engine: EngineType = EngineType.LOCAL_LLM
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class ChatResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.CHAT
    question: str
    answer: str


class AcademicResponse(BaseResponse):
    """Consolidated model for all STEM, Commercial, and Arts subjects."""
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.ACADEMIC
    question: str
    answer: str
    steps: List[str] = Field(default_factory=list)
    formulae_used: List[str] = Field(default_factory=list)
    key_terms: List[str] = Field(default_factory=list)


class ProgrammingResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.PROGRAMMING
    subject: Subject = Subject.PROGRAMMING
    engine: EngineType = EngineType.PROGRAMMING
    question: str
    code: str
    explanation: str
    programming_language: str = "python"


class TranslationResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.TRANSLATION
    engine: EngineType = EngineType.TRANSLATION
    source_text: str
    translated_text: str
    source_language: Language
    target_language: Language


class VoiceResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.VOICE
    engine: EngineType = EngineType.VOICE
    audio_file_path: Optional[str] = None
    transcription: str


class VisionResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.VISION
    engine: EngineType = EngineType.VISION
    image_path: Optional[str] = None
    analysis: str
    detected_objects: List[str] = Field(default_factory=list)


class RAGResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.RAG
    engine: EngineType = EngineType.RAG
    question: str
    answer: str
    documents: List[Dict[str, Any]] = Field(default_factory=list)


class ErrorResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.ERROR
    type: ResponseType = ResponseType.SYSTEM
    engine: EngineType = EngineType.SYSTEM
    message: str
    error_code: int = 500


class StreamResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.STREAM
    type: ResponseType = ResponseType.STREAM
    engine: EngineType = EngineType.LOCAL_LLM
    token: str