"""
=========================================================
Africa Offline AI Studio

Response Dispatcher Service

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Final stage processing service in the AI Core pipeline.
Validates, normalizes, enriches with telemetry metadata, and prepares
AIResponse payloads for API layers and frontends.
=========================================================
"""

import logging
import threading
import time
from typing import Any, Dict, Optional

from config.constants import APP_VERSION
from core.response import AIResponse

logger = logging.getLogger(__name__)


class ResponseDispatcher:
    """
    Thread-safe Singleton Response Dispatcher responsible for response validation,
    normalization, metadata enrichment, and standard dictionary serialization.
    """

    _instance: Optional["ResponseDispatcher"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "ResponseDispatcher":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
            return cls._instance

    def __init__(self) -> None:
        # Initialized once inside __new__ singleton constructor
        pass

    def dispatch(self, response: AIResponse, start_time: Optional[float] = None) -> AIResponse:
        """
        Validates, enriches, and normalizes an AIResponse instance.

        Parameters
        ----------
        response : AIResponse
            Raw or engine-generated response object.
        start_time : Optional[float]
            Optional execution start timestamp (time.time()) to compute latency.

        Returns
        -------
        AIResponse
            Enriched and validated AIResponse instance.
        """
        # 1. Validate response object if validation method is present
        if hasattr(response, "validate") and callable(response.validate):
            try:
                response.validate()
            except Exception as err:
                logger.error(f"[ResponseDispatcher] AIResponse validation failed: {err}")
                if hasattr(response, "status"):
                    response.status = "error"
                if hasattr(response, "error_message") and not response.error_message:
                    response.error_message = f"Validation Error: {str(err)}"

        # 2. Ensure metadata dictionary exists
        if not hasattr(response, "metadata") or response.metadata is None:
            response.metadata = {}

        # 3. Enrich metadata with global constants & runtime metrics
        now = time.time()
        response.metadata["version"] = APP_VERSION
        if not response.metadata.get("timestamp"):
            response.metadata["timestamp"] = getattr(response, "timestamp", None) or now

        if start_time is not None:
            latency_ms = round((now - start_time) * 1000, 2)
            response.metadata["latency_ms"] = latency_ms

        # 4. Structured telemetry logging
        status_str = getattr(response, "status", "success")
        engine_str = getattr(response, "engine", "Unknown")
        req_id = getattr(response, "request_id", "N/A")

        if status_str == "error":
            logger.warning(
                f"[ResponseDispatcher] [Request: {req_id}] ERROR from Engine '{engine_str}' | "
                f"Error: {getattr(response, 'error_message', 'Unspecified Error')}"
            )
        else:
            logger.info(
                f"[ResponseDispatcher] [Request: {req_id}] SUCCESS from Engine '{engine_str}' | "
                f"Latency: {response.metadata.get('latency_ms', 'N/A')}ms"
            )

        return response

    def dispatch_dict(self, response: AIResponse, start_time: Optional[float] = None) -> Dict[str, Any]:
        """
        Enriches the AIResponse and serializes it to a dictionary for API/JSON consumers.
        """
        enriched_response = self.dispatch(response, start_time=start_time)

        if hasattr(enriched_response, "to_dict") and callable(enriched_response.to_dict):
            return enriched_response.to_dict()

        return {
            "request_id": getattr(enriched_response, "request_id", None),
            "status": getattr(enriched_response, "status", "success"),
            "engine": getattr(enriched_response, "engine", "general"),
            "content": getattr(enriched_response, "content", ""),
            "error_message": getattr(enriched_response, "error_message", None),
            "metadata": getattr(enriched_response, "metadata", {}),
        }


# Global singleton instance export
dispatcher = ResponseDispatcher()