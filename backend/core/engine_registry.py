"""
=========================================================
Africa Offline AI Studio

Engine Registry Service

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized thread-safe registry and service locator for managing 
AI engine instances, engine discovery, lifecycle initialization,
and system health checks across all domain solvers.
=========================================================
"""

import logging
import threading
from typing import Dict, ItemsView, List, Optional

from ai_core.base_engine import BaseEngine
from ai_core.exceptions import EngineNotFoundError, EngineRegistrationError

logger = logging.getLogger(__name__)


class EngineRegistry:
    """
    Thread-safe Singleton Engine Registry managing AI execution engine instances.
    """

    _instance: Optional["EngineRegistry"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "EngineRegistry":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                # Proper type hint applied during singleton instantiation
                cls._instance._engines: Dict[str, BaseEngine] = {}
            return cls._instance

    def __init__(self) -> None:
        # Attributes initialized once via __new__ singleton pattern
        pass

    def register(
        self, 
        key: str, 
        engine: BaseEngine, 
        override: bool = False
    ) -> None:
        """
        Registers an engine instance under a canonical string key or domain identifier.
        """
        clean_key = key.strip().lower()

        if not isinstance(engine, BaseEngine):
            raise EngineRegistrationError(
                f"Cannot register '{clean_key}': Engine must inherit from BaseEngine."
            )

        with self._lock:
            if clean_key in self._engines and not override:
                raise EngineRegistrationError(
                    f"Engine key '{clean_key}' is already registered. Set override=True to replace."
                )

            self._engines[clean_key] = engine
            logger.info(
                f"[EngineRegistry] Registered '{engine.engine_name}' under key: '{clean_key}'"
            )

    def get(self, key: str, fallback_key: Optional[str] = "general") -> BaseEngine:
        """
        Retrieves a registered engine by key with an optional fallback engine.
        """
        clean_key = key.strip().lower()

        if clean_key in self._engines:
            return self._engines[clean_key]

        if fallback_key and fallback_key in self._engines:
            logger.warning(
                f"[EngineRegistry] Engine '{clean_key}' not found. Falling back to '{fallback_key}'."
            )
            return self._engines[fallback_key]

        raise EngineNotFoundError(f"Engine key '{clean_key}' is not registered in EngineRegistry.")

    def has(self, key: str) -> bool:
        """Checks if an engine key is registered."""
        return key.strip().lower() in self._engines

    def __contains__(self, key: str) -> bool:
        """
        Pythonic dunder method. Allows usage like: `if "physics" in registry:`
        """
        return key.strip().lower() in self._engines

    def count(self) -> int:
        """Returns the total number of registered engines."""
        return len(self._engines)

    def items(self) -> ItemsView[str, BaseEngine]:
        """Returns a view of the engine dictionary items for iteration/debugging."""
        return self._engines.items()

    def available_engines(self) -> List[str]:
        """Returns a list of all currently registered engine keys."""
        return list(self._engines.keys())

    def initialize_all(self) -> None:
        """Pre-loads GGUF models/weights across all registered engines at startup."""
        logger.info("[EngineRegistry] Initializing all registered engines...")
        for key, engine in self._engines.items():
            if not engine.is_initialized:
                logger.info(f"Initializing {engine.engine_name}")
                try:
                    engine.initialize()
                except Exception as err:
                    logger.error(f"[EngineRegistry] Failed to initialize engine '{key}': {err}")

    def health_check_all(self) -> Dict[str, bool]:
        """
        Runs a health check across all registered engines.
        """
        return {key: engine.health_check() for key, engine in self._engines.items()}

    def unregister(self, key: str) -> None:
        """Removes a specific engine from the registry. Useful for test teardowns."""
        with self._lock:
            self._engines.pop(key.strip().lower(), None)
            logger.info(f"[EngineRegistry] Unregistered engine key: '{key}'")

    def unregister_all(self) -> None:
        """Clears all engine registrations."""
        with self._lock:
            self._engines.clear()
            logger.info("[EngineRegistry] All engines unregistered.")


# Global singleton instance export
registry = EngineRegistry()