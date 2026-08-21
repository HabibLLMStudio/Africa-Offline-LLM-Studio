"""
Africa Offline AI Studio - Response Factories

Factory functions that produce clean, validated Python dictionaries for clients.
"""

from typing import Any, Dict, List, Optional

from .enums import (
    EducationLevel,
    EngineType,
    Language,
    Subject,
)
from .models import (
    AcademicResponse,
    ChatResponse,
    ErrorResponse,
    ProgrammingResponse,
    RAGResponse,
    StreamResponse,
    TranslationResponse,
    VisionResponse,
    VoiceResponse,
)
from .validators import validate_confidence, validate_metadata


def build_chat_response(
    question: str,
    answer: str,
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.GENERAL,
    engine: EngineType = EngineType.CHAT,
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return ChatResponse(
        question=question,
        answer=answer,
        language=language,
        education_level=education_level,
        engine=engine,
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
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
    engine: EngineType = EngineType.ACADEMIC,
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
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_programming_response(
    question: str,
    code: str,
    explanation: str,
    programming_language: str = "python",
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.UNIVERSITY,
    engine: EngineType = EngineType.PROGRAMMING,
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
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_translation_response(
    source_text: str,
    translated_text: str,
    source_language: Language,
    target_language: Language,
    engine: EngineType = EngineType.TRANSLATION,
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
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_voice_response(
    transcription: str,
    audio_file_path: Optional[str] = None,
    language: Language = Language.HAUSA,
    engine: EngineType = EngineType.VOICE,
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return VoiceResponse(
        transcription=transcription,
        audio_file_path=audio_file_path,
        language=language,
        engine=engine,
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_vision_response(
    analysis: str,
    image_path: Optional[str] = None,
    detected_objects: Optional[List[str]] = None,
    language: Language = Language.ENGLISH,
    engine: EngineType = EngineType.VISION,
    confidence: float = 1.0,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return VisionResponse(
        analysis=analysis,
        image_path=image_path,
        detected_objects=detected_objects or [],
        language=language,
        engine=engine,
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_rag_response(
    question: str,
    answer: str,
    documents: List[Dict[str, Any]],
    subject: Subject = Subject.GENERAL,
    language: Language = Language.ENGLISH,
    education_level: EducationLevel = EducationLevel.GENERAL,
    engine: EngineType = EngineType.RAG,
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
        confidence=validate_confidence(confidence),
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_error_response(
    message: str,
    error_code: int = 500,
    language: Language = Language.ENGLISH,
    engine: EngineType = EngineType.SYSTEM,
    metadata: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    return ErrorResponse(
        message=message,
        error_code=error_code,
        language=language,
        engine=engine,
        metadata=validate_metadata(metadata),
    ).model_dump()


def build_stream_response(
    token: str,
    language: Language = Language.ENGLISH,
    engine: EngineType = EngineType.LOCAL_LLM,
) -> Dict[str, Any]:
    return StreamResponse(
        token=token,
        language=language,
        engine=engine,
    ).model_dump()


# --- Stubs for Future Engine Implementations ---

def build_assessment_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Assessment engine factory will be implemented in future phase.")


def build_curriculum_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Curriculum engine factory will be implemented in future phase.")


def build_exam_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Exam engine factory will be implemented in future phase.")


def build_animation_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Animation engine factory will be implemented in future phase.")


def build_reasoning_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Reasoning engine factory will be implemented in future phase.")


def build_speech_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Speech engine factory will be implemented in future phase.")


def build_image_response(*args, **kwargs) -> Dict[str, Any]:
    raise NotImplementedError("Image generation factory will be implemented in future phase.")