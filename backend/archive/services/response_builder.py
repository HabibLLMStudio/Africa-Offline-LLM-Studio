"""
Africa Offline AI Studio - Response Builder Module

Standardized response schemas, enums, models, and factory functions 
for all current and planned AI engines within the framework.

Author: Habib Aliyu Yunus
"""

from datetime import datetime, timezone
from enum import Enum
from typing import Any, Dict, List, Optional
import uuid
from pydantic import BaseModel, Field


# =========================================================
# Strict Architectural Enums
# =========================================================

class ResponseStatus(str, Enum):
    SUCCESS = "success"
    ERROR = "error"
    STREAM = "stream"


class ResponseType(str, Enum):
    """Categorical response types to keep the architecture future-proof."""
    CHAT = "chat"
    ACADEMIC = "academic"
    PROGRAMMING = "programming"
    VISION = "vision"
    VOICE = "voice"
    RAG = "rag"
    TRANSLATION = "translation"
    SYSTEM = "system"
    STREAM = "stream"


class Subject(str, Enum):
    GENERAL = "General"
    MATHEMATICS = "Mathematics"
    PHYSICS = "Physics"
    CHEMISTRY = "Chemistry"
    BIOLOGY = "Biology"
    ENGLISH = "English"
    PROGRAMMING = "Programming"
    SOCIAL_STUDIES = "Social Studies"
    CIVIC_EDUCATION = "Civic Education"


class EducationLevel(str, Enum):
    PRIMARY = "Primary"
    JSS = "Junior Secondary (JSS)"
    SSS = "Senior Secondary (SSS)"
    UNIVERSITY = "University"
    GENERAL = "General"


class Language(str, Enum):
    ENGLISH = "English"
    HAUSA = "Hausa"
    YORUBA = "Yoruba"
    IGBO = "Igbo"
    PIDGIN = "Nigerian Pidgin"
    SWAHILI = "Swahili"
    FRENCH = "French"
    ARABIC = "Arabic"


# =========================================================
# Base Model
# =========================================================

class BaseResponse(BaseModel):
    """Base response payload inherited by every studio engine response."""
    status: ResponseStatus
    type: ResponseType
    response_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: str = Field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat()
    )
    language: Language = Language.ENGLISH
    subject: Subject = Subject.GENERAL
    education_level: EducationLevel = EducationLevel.GENERAL
    engine: str = "LocalLLM"
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)
    metadata: Dict[str, Any] = Field(default_factory=dict)


# =========================================================
# Specific Engine Models
# =========================================================

class ChatResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.CHAT
    question: str
    answer: str


class AcademicResponse(BaseResponse):
    """Consolidated model for all STEM & Humanities subjects."""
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
    question: str
    code: str
    explanation: str
    programming_language: str = "python"


class TranslationResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.TRANSLATION
    source_text: str
    translated_text: str
    source_language: Language
    target_language: Language


class VoiceResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.VOICE
    engine: str = "Whisper Engine"
    audio_file_path: Optional[str] = None
    transcription: str


class VisionResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.VISION
    engine: str = "Vision Model"
    image_path: Optional[str] = None
    analysis: str
    detected_objects: List[str] = Field(default_factory=list)


class RAGResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.SUCCESS
    type: ResponseType = ResponseType.RAG
    engine: str = "Vector Knowledge Base"
    question: str
    answer: str
    documents: List[Dict[str, Any]] = Field(default_factory=list)


class ErrorResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.ERROR
    type: ResponseType = ResponseType.SYSTEM
    engine: str = "System Engine"
    message: str
    error_code: int = 500


class StreamResponse(BaseResponse):
    status: ResponseStatus = ResponseStatus.STREAM
    type: ResponseType = ResponseType.STREAM
    token: str


# =========================================================
# Active Factory Functions
# =========================================================

def build_chat_response(
    question: str,
    answer: str,
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.GENERAL,
    engine: str = "LocalLLM",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return ChatResponse(
        question=question,
        answer=answer,
        language=language,
        education_level=education_level,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_academic_response(
    question: str,
    answer: str,
    subject: Subject = Subject.GENERAL,
    steps: Optional[List[str]] = None,
    formulae_used: Optional[List[str]] = None,
    key_terms: Optional[List[str]] = None,
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.SSS,
    engine: str = "Academic Engine",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return AcademicResponse(
        question=question,
        answer=answer,
        subject=subject,
        steps=steps or [],
        formulae_used=formulae_used or [],
        key_terms=key_terms or [],
        language=language,
        education_level=education_level,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_programming_response(
    question: str,
    code: str,
    explanation: str,
    programming_language: str = "python",
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.UNIVERSITY,
    engine: str = "Code Engine",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return ProgrammingResponse(
        question=question,
        code=code,
        explanation=explanation,
        programming_language=programming_language,
        language=language,
        education_level=education_level,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_translation_response(
    source_text: str,
    translated_text: str,
    source_language: Language,
    target_language: Language,
    engine: str = "Translation Engine",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return TranslationResponse(
        source_text=source_text,
        translated_text=translated_text,
        source_language=source_language,
        target_language=target_language,
        language=target_language,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_voice_response(
    transcription: str,
    audio_file_path: Optional[str] = None,
    language: Language = Language.HAUSA,
    engine: str = "Whisper Engine",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return VoiceResponse(
        transcription=transcription,
        audio_file_path=audio_file_path,
        language=language,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_vision_response(
    analysis: str,
    image_path: Optional[str] = None,
    detected_objects: Optional[List[str]] = None,
    language: Language = Language.ENGLISH,
    engine: str = "Vision Model",
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return VisionResponse(
        analysis=analysis,
        image_path=image_path,
        detected_objects=detected_objects or [],
        language=language,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_rag_response(
    question: str,
    answer: str,
    documents: List[Dict[str, Any]],
    subject: Subject = Subject.GENERAL,
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.GENERAL,
    engine: str = "Vector Search Base",
    confidence: float = 0.85,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return RAGResponse(
        question=question,
        answer=answer,
        documents=documents,
        subject=subject,
        language=language,
        education_level=education_level,
        engine=engine,
        confidence=confidence,
        metadata=metadata or {},
    ).model_dump()


def build_error_response(
    message: str,
    error_code: int = 500,
    engine: str = "System Engine",
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return ErrorResponse(
        message=message,
        error_code=error_code,
        engine=engine,
        metadata=metadata or {},
    ).model_dump()


def build_stream_response(token: str, engine: str = "LocalLLM Streamer") -> Dict[str, Any]:
    return StreamResponse(token=token, engine=engine).model_dump()


# =========================================================
# Future Engines Stubs (Architectural Completeness)
# =========================================================

def build_assessment_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Assessment engine factory is planned for future release.")


def build_curriculum_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Curriculum engine factory is planned for future release.")


def build_exam_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Exam engine factory is planned for future release.")


def build_animation_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Animation engine factory is planned for future release.")


def build_reasoning_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Reasoning engine factory is planned for future release.")


def build_speech_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Speech synthesis factory is planned for future release.")


def build_image_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Image generation engine factory is planned for future release.")