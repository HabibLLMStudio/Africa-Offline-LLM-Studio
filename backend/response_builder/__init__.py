"""
Africa Offline AI Studio - Response Builder Package Entrypoint
"""

from .enums import (
    EducationLevel,
    EngineType,
    Language,
    ResponseStatus,
    ResponseType,
    Subject,
)
from .factories import (
    build_academic_response,
    build_animation_response,
    build_assessment_response,
    build_chat_response,
    build_curriculum_response,
    build_error_response,
    build_exam_response,
    build_image_response,
    build_programming_response,
    build_rag_response,
    build_reasoning_response,
    build_speech_response,
    build_stream_response,
    build_translation_response,
    build_vision_response,
    build_voice_response,
)
from .models import (
    AcademicResponse,
    BaseResponse,
    ChatResponse,
    ErrorResponse,
    ProgrammingResponse,
    RAGResponse,
    StreamResponse,
    TranslationResponse,
    VisionResponse,
    VoiceResponse,
)

__all__ = [
    # Enums
    "ResponseStatus",
    "ResponseType",
    "EngineType",
    "Subject",
    "EducationLevel",
    "Language",
    # Models
    "BaseResponse",
    "ChatResponse",
    "AcademicResponse",
    "ProgrammingResponse",
    "TranslationResponse",
    "VoiceResponse",
    "VisionResponse",
    "RAGResponse",
    "ErrorResponse",
    "StreamResponse",
    # Factory Functions
    "build_chat_response",
    "build_academic_response",
    "build_programming_response",
    "build_translation_response",
    "build_voice_response",
    "build_vision_response",
    "build_rag_response",
    "build_error_response",
    "build_stream_response",
    "build_assessment_response",
    "build_curriculum_response",
    "build_exam_response",
    "build_animation_response",
    "build_reasoning_response",
    "build_speech_response",
    "build_image_response",
]