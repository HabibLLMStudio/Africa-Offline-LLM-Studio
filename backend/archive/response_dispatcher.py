"""
=========================================================
Africa Offline AI Studio

Response Dispatcher

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Central dispatcher responsible for routing engine outputs
to the appropriate response builder.

No AI engine should call the Response Builder directly.
=========================================================
"""

import logging
from typing import Any, Dict

from services.response_builder.factories import (
    build_academic_response,
    build_chat_response,
    build_error_response,
    build_programming_response,
    build_rag_response,
    build_stream_response,
    build_translation_response,
    build_vision_response,
    build_voice_response,
)

logger = logging.getLogger(__name__)


class ResponseDispatcher:
    """
    Central Response Dispatcher.

    Receives raw engine outputs and converts them into
    standardized frontend responses via response builder factories.
    """

    def __init__(self):
        logger.info("Response Dispatcher Initialized.")

    # =====================================================
    # MAIN DISPATCHER
    # =====================================================

    def dispatch(
        self,
        response_type: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Routes the engine response payload to the appropriate handler.

        Parameters
        ----------
        response_type : str
            Target output type ('chat', 'academic', 'programming', etc.).
        **kwargs : Any
            Raw response parameters from the executing engine.

        Returns
        -------
        Dict[str, Any]
            Standardized response payload dictionary.
        """
        dispatch_table = {
            "chat": self.dispatch_chat,
            "academic": self.dispatch_academic,
            "programming": self.dispatch_programming,
            "translation": self.dispatch_translation,
            "voice": self.dispatch_voice,
            "vision": self.dispatch_vision,
            "rag": self.dispatch_rag,
            "error": self.dispatch_error,
            "stream": self.dispatch_stream,
        }

        key = response_type.lower() if response_type else ""
        handler = dispatch_table.get(key)

        if handler is None:
            logger.error(f"Response Dispatcher received unknown response type: '{response_type}'")
            return build_error_response(
                message=f"Unknown response type: {response_type}"
            )

        logger.info(f"Dispatching engine output to handler [{key}]...")
        return handler(**kwargs)

    # =====================================================
    # CHAT
    # =====================================================

    def dispatch_chat(self, **kwargs: Any) -> Dict[str, Any]:
        return build_chat_response(**kwargs)

    # =====================================================
    # ACADEMIC
    # =====================================================

    def dispatch_academic(self, **kwargs: Any) -> Dict[str, Any]:
        return build_academic_response(**kwargs)

    # =====================================================
    # PROGRAMMING
    # =====================================================

    def dispatch_programming(self, **kwargs: Any) -> Dict[str, Any]:
        return build_programming_response(**kwargs)

    # =====================================================
    # TRANSLATION
    # =====================================================

    def dispatch_translation(self, **kwargs: Any) -> Dict[str, Any]:
        return build_translation_response(**kwargs)

    # =====================================================
    # VOICE
    # =====================================================

    def dispatch_voice(self, **kwargs: Any) -> Dict[str, Any]:
        return build_voice_response(**kwargs)

    # =====================================================
    # VISION
    # =====================================================

    def dispatch_vision(self, **kwargs: Any) -> Dict[str, Any]:
        return build_vision_response(**kwargs)

    # =====================================================
    # RAG
    # =====================================================

    def dispatch_rag(self, **kwargs: Any) -> Dict[str, Any]:
        return build_rag_response(**kwargs)

    # =====================================================
    # ERROR
    # =====================================================

    def dispatch_error(self, **kwargs: Any) -> Dict[str, Any]:
        return build_error_response(**kwargs)

    # =====================================================
    # STREAM
    # =====================================================

    def dispatch_stream(self, **kwargs: Any) -> Dict[str, Any]:
        return build_stream_response(**kwargs)


# Singleton Instance
dispatcher = ResponseDispatcher()