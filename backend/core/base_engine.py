"""
=========================================================
Africa Offline AI Studio

Base Engine Abstract Contract

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Abstract Base Class (ABC) and runtime execution wrapper for all 
specialized AI execution engines (Mathematics, Physics, Chemistry,
Programming, RAG, Vision, etc.).

Handles:
- Lifecycle pre-loading & initialization
- Automated wall-clock latency measurement
- Centralized error boundaries & exception trapping
- Request validation and metadata attribution
=========================================================
"""

from abc import ABC, abstractmethod
import logging
import time
from typing import Any, Dict, Optional

from config.enums import ResponseStatus, ResponseType
from core.exceptions import AIStudioError
from core.request import AIRequest
from core.response import AIResponse

logger = logging.getLogger(__name__)


class BaseEngine(ABC):
    """
    Abstract Base Class defining the operational contract and runtime wrapper 
    for all AI Studio domain engines.

    Attributes
    ----------
    engine_name : str
        Canonical name of the execution engine.
    version : str
        Semantic version string.
    is_initialized : bool
        Flag indicating if underlying GGUF model binaries or vector indices are loaded.
    """

    def __init__(self, engine_name: str = "Base Engine", version: str = "1.0.0"):
        self.engine_name: str = engine_name.strip()
        self.version: str = version.strip()
        self.is_initialized: bool = False

    def initialize(self) -> None:
        """
        Preloads GGUF model binaries, weights, or vector embeddings into memory (RAM/VRAM).
        Subclasses should override this method to perform actual hardware pre-loading.
        """
        self.is_initialized = True
        logger.info(f"[{self.engine_name} v{self.version}] Initialized successfully.")

    def health_check(self) -> bool:
        """
        Verifies whether the engine and its required model binaries are operational.
        """
        return self.is_initialized

    def execute(self, request: AIRequest) -> AIResponse:
        """
        Public runtime execution wrapper. 
        Enforces validation, timing, logging, and error handling around the 
        subclass process() method.

        Parameters
        ----------
        request : AIRequest
            Validated incoming user request object.

        Returns
        -------
        AIResponse
            Standardized system response payload.
        """
        start_time = time.perf_counter()

        try:
            # 1. Ensure model/resource initialization
            if not self.is_initialized:
                self.initialize()

            # 2. Validate request payload
            if hasattr(request, "validate") and callable(request.validate):
                request.validate()

            logger.info(f"[{self.engine_name}] Processing query: '{request.question[:50]}...'")

            # 3. Process query via concrete engine implementation
            response = self.process(request)

            # 4. Attach execution metadata
            elapsed_time = round(time.perf_counter() - start_time, 4)
            response.engine = self.engine_name
            response.metadata["execution_time"] = elapsed_time

            return response

        except AIStudioError as err:
            elapsed_time = round(time.perf_counter() - start_time, 4)
            logger.error(f"[{self.engine_name}] Studio Exception: {err.message}")
            
            return AIResponse.error(
                message=str(err),
                status=ResponseStatus.ERROR,
                response_type=ResponseType.SYSTEM,
                engine=self.engine_name,
                metadata={
                    **err.to_dict(),
                    "execution_time": elapsed_time,
                },
            )

        except Exception as err:
            elapsed_time = round(time.perf_counter() - start_time, 4)
            logger.exception(f"[{self.engine_name}] Unhandled Internal Failure: {str(err)}")
            
            return AIResponse.error(
                message=f"An unexpected engine error occurred: {str(err)}",
                status=ResponseStatus.ERROR,
                response_type=ResponseType.SYSTEM,
                engine=self.engine_name,
                metadata={
                    "error_type": err.__class__.__name__,
                    "execution_time": elapsed_time,
                },
            )

    @abstractmethod
    def process(self, request: AIRequest) -> AIResponse:
        """
        Abstract execution hook. Subclasses implement custom LLM inference, 
        sympy solving, or RAG retrieval inside this method.

        Parameters
        ----------
        request : AIRequest
            Incoming AI request payload.

        Returns
        -------
        AIResponse
            Constructed response payload prior to metadata timing attribution.
        """
        raise NotImplementedError("Subclasses must implement process().")