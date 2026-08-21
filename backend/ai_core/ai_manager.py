"""
=========================================================
Africa Offline AI Studio

AI Manager Orchestrator

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Central orchestration service and primary entry point for the AI runtime.
Coordinates request validation, routing, engine execution, response
dispatching, and lifecycle management across all specialized domain engines.
=========================================================
"""

import logging
import threading
from typing import Any, Dict, Optional

from core.exceptions import AIStudioError
from core.request import AIRequest
from core.response import AIResponse

from ai_core.engine_registry import registry
from ai_core.engine_router import router
from ai_core.response_dispatcher import dispatcher

logger = logging.getLogger(__name__)


class AIManager:
    """
    Singleton Manager serving as the top-level facade and orchestrator 
    for the AI Core runtime environment.
    """

    _instance: Optional["AIManager"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "AIManager":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._registry = registry
                cls._instance._router = router
                cls._instance._dispatcher = dispatcher
                cls._instance._is_ready = False
            return cls._instance

    def __init__(self) -> None:
        # Attributes initialized once via __new__ singleton pattern
        pass

    def initialize(self) -> None:
        """
        Initializes the AI Core runtime environment.
        Pre-loads all registered models, embeddings, and engine dependencies.
        """
        with self._lock:
            if self._is_ready:
                logger.info("[AIManager] AI Core runtime is already initialized.")
                return

            logger.info("[AIManager] Initializing AI Core runtime environment...")
            
            # Step 1: Pre-load registered LLM/GGUF engines
            self._registry.initialize_all()

            # Note: Future extensions for Embeddings, RAG Vector Stores,
            # OCR engines, and Voice models will hook into this boot sequence.

            self._is_ready = True
            logger.info("[AIManager] AI Core runtime environment is ready.")

    def process_request(self, request: AIRequest) -> AIResponse:
        """
        Main execution workflow pipeline for processing user queries.

        Enterprise Pipeline:
        AIRequest.validate() 
                ↓
           EngineRouter 
                ↓
          EngineRegistry 
                ↓
          Target BaseEngine 
                ↓
            AIResponse 
                ↓
        ResponseDispatcher

        Parameters
        ----------
        request : AIRequest
            Validated request object containing query parameters and metadata.

        Returns
        -------
        AIResponse
            Final formatted and dispatched system response.
        """
        req_id = getattr(request, "id", "N/A")

        try:
            # Enforce automatic runtime boot if not yet initialized
            if not self._is_ready:
                self.initialize()

            # Step 1: Request Contract Validation
            request.validate()

            logger.info(
                f"[AIManager] Processing Request [{req_id}] | "
                f"Subject: '{request.subject}' | Level: '{request.level}' | "
                f"Lang: '{request.language}' | Intent: '{getattr(request, 'intent', 'general')}'"
            )

            # Step 2: Route request to targeted BaseEngine
            engine = self._router.route(request)
            logger.info(f"[AIManager] Request [{req_id}] routed to engine: '{engine.engine_name}'")

            # Step 3: Execute query through selected engine
            raw_response = engine.execute(request)

            # Step 4: Dispatch final formatted response
            final_response = self._dispatcher.dispatch(raw_response)
            
            logger.info(f"[AIManager] Request [{req_id}] successfully completed by '{engine.engine_name}'.")
            return final_response

        except AIStudioError as err:
            logger.error(f"[AIManager] Studio Exception on Request [{req_id}]: {err.message}")
            error_response = AIResponse.error(
                message=err.message,
                engine="AIManager",
                details=err.details,
            )
            return self._dispatcher.dispatch(error_response)

        except Exception as err:
            logger.exception(f"[AIManager] Unexpected execution failure on Request [{req_id}]: {str(err)}")
            error_response = AIResponse.error(
                message=f"System Orchestration Failure: {str(err)}",
                engine="AIManager",
                details={"error_type": err.__class__.__name__},
            )
            return self._dispatcher.dispatch(error_response)

    def health_check(self) -> Dict[str, Any]:
        """
        Performs a comprehensive health check across the AI Core runtime.

        Returns
        -------
        Dict[str, Any]
            Detailed health diagnostics including system readiness and engine statuses.
        """
        engine_health = self._registry.health_check_all()
        all_healthy = all(engine_health.values()) if engine_health else False

        return {
            "status": "healthy" if (self._is_ready and all_healthy) else "degraded",
            "is_ready": self._is_ready,
            "registered_engines_count": self._registry.count(),
            "engines": engine_health,
        }


# Global singleton instance export
manager = AIManager()