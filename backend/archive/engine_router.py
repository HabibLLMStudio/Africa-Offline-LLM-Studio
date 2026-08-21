"""
=========================================================
Africa Offline AI Studio
Engine Router

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Central router responsible for directing every user request
to the appropriate AI engine.

The router NEVER solves problems itself. It delegates query 
analysis to dedicated detectors and routes execution to 
registered specialized engines adhering to the process() API.
=========================================================
"""

import logging
from typing import Any, Callable, Dict, List, Optional

# Import detectors as defined in your architecture specification
from ai_core.detectors.intent_detector import detector as intent_detector
from ai_core.detectors.subject_detector import detector as subject_detector

logger = logging.getLogger(__name__)


class EngineRouter:
    """
    Central routing system.

    Responsible for selecting the correct engine, registering core modules,
    and delegating query execution.
    """

    def __init__(self):
        self.engines: Dict[str, Any] = {}
        self.default_engine_name: Optional[str] = "rag"  # Fallback engine key if unmapped

    def register_engine(
        self,
        name: str,
        engine: Any,
    ) -> None:
        """
        Register an AI engine.

        Parameters
        ----------
        name : str
            Unique key identifying the engine (e.g., 'mathematics', 'physics', 'rag').
        engine : Any
            Callable or class instance that implements a `process(question, **kwargs)` method.
        """
        key = name.lower()
        self.engines[key] = engine
        logger.info(f"Registered engine: {name}")

    def unregister_engine(
        self,
        name: str,
    ) -> None:
        """
        Remove an engine from the registry.
        """
        key = name.lower()
        if key in self.engines:
            self.engines.pop(key, None)
            logger.info(f"Unregistered engine: {name}")

    def get_engine(
        self,
        name: str,
    ) -> Optional[Any]:
        """
        Retrieve an engine by name key.
        """
        if not name:
            return None
        return self.engines.get(name.lower())

    def available_engines(self) -> List[str]:
        """
        Return a list of all currently registered engine keys.
        """
        return list(self.engines.keys())

    def detect_subject(
        self,
        question: str,
    ) -> str:
        """
        Detect the core subject of the question by delegating to subject_detector.
        """
        return subject_detector.detect(question)

    def detect_intent(
        self,
        question: str,
    ) -> str:
        """
        Detect the action intent of the question by delegating to intent_detector.
        """
        return intent_detector.detect(question)

    def route(
        self,
        question: str,
    ) -> Dict[str, Any]:
        """
        Decide which engine should answer the query without executing it.

        Returns
        -------
        Dict[str, Any]
            Dictionary containing 'subject', 'intent', 'engine_name', and 'engine' instance.
        """
        subject = self.detect_subject(question)
        intent = self.detect_intent(question)

        # Attempt to retrieve engine mapped to detected subject
        engine_key = subject.lower() if subject else ""
        engine = self.get_engine(engine_key)

        # Fallback handling if no specialized engine matches the subject
        if engine is None and self.default_engine_name:
            engine_key = self.default_engine_name
            engine = self.get_engine(self.default_engine_name)

        return {
            "subject": subject,
            "intent": intent,
            "engine_name": engine_key,
            "engine": engine,
        }

    def execute(
        self,
        question: str,
        **kwargs: Any,
    ) -> Any:
        """
        Route and execute the query against the selected engine.

        Every registered engine MUST implement:
            process(question, **kwargs) -> Dict[str, Any]
        """
        routing = self.route(question)
        engine = routing["engine"]

        if engine is None:
            raise ValueError(
                f"No engine registered for subject: '{routing['subject']}' "
                f"and fallback engine '{self.default_engine_name}' is unavailable. "
                f"Available engines: {self.available_engines()}"
            )

        # Verify target engine adheres to the standard interface contract
        if not hasattr(engine, "process") or not callable(getattr(engine, "process")):
            # If the registered object is itself a callable function/class constructor
            if callable(engine):
                return engine(question, **kwargs)
            raise AttributeError(
                f"Registered engine for '{routing['engine_name']}' does not implement a callable 'process(question, **kwargs)' method."
            )

        logger.info(
            f"Routing query to engine ['{routing['engine_name']}'] | Subject: {routing['subject']} | Intent: {routing['intent']}"
        )

        return engine.process(
            question,
            **kwargs,
        )


# Singleton Instance
router = EngineRouter()