"""
=========================================================
Africa Offline AI Studio

AI Manager

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Central Intelligence Controller (CEO) for Africa Offline AI Studio.

Coordinates query analysis across all four core detectors 
(Intent, Subject, Language, Level), builds the unified execution request, 
routes it to the targeted engine, and dispatches the standardized response.
=========================================================
"""

import logging
from typing import Any, Dict, Optional

# Import Detector Singletons
from ai_core.detectors.intent_detector import detector as intent_detector
from ai_core.detectors.language_detector import language_detector
from ai_core.detectors.level_detector import level_detector
from ai_core.detectors.subject_detector import detector as subject_detector

# Import Router and Dispatcher Singletons / Classes
from ai_core.engine_router import EngineRouter
from ai_core.response_dispatcher import dispatcher as response_dispatcher

logger = logging.getLogger(__name__)


class AIManager:
    """
    Central brain of Africa Offline AI Studio.

    Responsibilities:
    -----------------
    1. Detect Intent
    2. Detect Subject
    3. Detect Language
    4. Detect Education Level
    5. Route Request to Correct AI Engine
    6. Dispatch Standardized Final Response
    """

    def __init__(self):
        self.router = EngineRouter()
        self.dispatcher = response_dispatcher
        logger.info("AIManager (CEO) initialized successfully.")

    def process(
        self,
        question: str,
        context: Optional[Dict[str, Any]] = None,
    ) -> Dict[str, Any]:
        """
        Executes the full end-to-end AI orchestration workflow.

        Parameters
        ----------
        question : str
            The input query or command from the user.
        context : Optional[Dict[str, Any]]
            Additional execution state (e.g., chat_history, image_path, stream_callback).

        Returns
        -------
        Dict[str, Any]
            Standardized, schema-validated response dictionary formatted for the frontend.
        """
        # Guardrail for empty input
        if not question or not question.strip():
            logger.warning("AIManager received an empty question.")
            return self.dispatcher.dispatch(
                response_type="error",
                message="Question cannot be empty.",
                error_code=400,
            )

        q_clean = question.strip()
        extra_context = context or {}

        try:
            # -------------------------------------
            # 1. Detect Intent
            # -------------------------------------
            intent = intent_detector.detect(q_clean)

            # -------------------------------------
            # 2. Detect Subject
            # -------------------------------------
            subject = subject_detector.detect(q_clean)

            # -------------------------------------
            # 3. Detect Language
            # -------------------------------------
            language = language_detector.detect(q_clean)

            # -------------------------------------
            # 4. Detect Education Level
            # -------------------------------------
            level = level_detector.detect(q_clean)

            logger.info(
                f"Detection Completed | Intent: {intent} | Subject: {subject} | "
                f"Language: {language} | Level: {level}"
            )

            # -------------------------------------
            # 5. Build Unified Request Payload
            # -------------------------------------
            request = {
                "question": q_clean,
                "intent": intent,
                "subject": subject,
                "language": language,
                "level": level,
                "context": extra_context,
            }

            # -------------------------------------
            # 6. Route Request to Engine
            # -------------------------------------
            route_result = self.router.route(request)

            # -------------------------------------
            # 7. Dispatch Final Response
            # -------------------------------------
            # Unpack response_type and engine execution parameters safely
            if isinstance(route_result, dict):
                response_type = route_result.get("response_type", "chat")
                data = route_result.get("data", route_result)
                
                # If data is a dictionary, unpack into kwargs
                if isinstance(data, dict):
                    return self.dispatcher.dispatch(
                        response_type=response_type,
                        **data,
                    )
                
                return self.dispatcher.dispatch(
                    response_type=response_type,
                    payload=data,
                )

            # Fallback for direct string or raw engine output
            return self.dispatcher.dispatch(
                response_type="chat",
                answer=str(route_result),
            )

        except Exception as e:
            logger.error(f"Execution error inside AIManager workflow: {str(e)}", exc_info=True)
            return self.dispatcher.dispatch(
                response_type="error",
                message="An internal system error occurred while processing your query.",
                error_code=500,
                metadata={"error_details": str(e)},
            )


# Global Singleton Instance
manager = AIManager()