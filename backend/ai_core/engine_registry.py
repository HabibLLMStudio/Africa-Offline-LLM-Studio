"""
=========================================================
Africa Offline AI Studio

Engine Registry Service

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized, thread-safe registry maintaining the lifecycle, instance store,
and health status of all registered domain engines (Mathematics, Physics,
Chemistry, Programming, RAG, General, etc.).
=========================================================
"""

import logging
import threading
from typing import Dict, List, Optional, Type

from core.exceptions import EngineNotFoundError
from ai_core.base_engine import BaseEngine

logger = logging.getLogger(__name__)


class EngineRegistry:
    """
    Thread-safe Singleton Registry managing the registration, lookup,
    initialization, and diagnostics for all AI domain engines.
    """

    _instance: Optional["EngineRegistry"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "EngineRegistry":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._engines: Dict[str, BaseEngine] = {}
                cls._instance._registered_engines: Dict[str, Type[BaseEngine]] = {}
            return cls._instance

    def __init__(self) -> None:
        # Initialized once inside __new__ singleton constructor
        pass

    def register(self, key: str, engine_cls: Type[BaseEngine]) -> None:
        """
        Registers an engine class under a specific lookup key.
        Prevents accidental engine class overwrites.
        """
        with self._lock:
            clean_key = key.strip().lower()

            if clean_key in self._registered_engines:
                logger.warning(
                    f"[EngineRegistry] Engine '{clean_key}' is already registered with "
                    f"class '{self._registered_engines[clean_key].__name__}'. Skipping duplicate registration."
                )
                return

            self._registered_engines[clean_key] = engine_cls
            logger.info(
                f"[EngineRegistry] Registered engine class '{engine_cls.__name__}' under key '{clean_key}'."
            )

    def register_decorator(self, key: str):
        """
        Decorator pattern for registering engines directly above class definitions.
        """
        def decorator(cls: Type[BaseEngine]):
            self.register(key, cls)
            return cls
        return decorator

    def unregister(self, key: str) -> None:
        """
        Unregisters an engine class and removes its active instance.
        """
        with self._lock:
            clean_key = key.strip().lower()
            self._engines.pop(clean_key, None)
            self._registered_engines.pop(clean_key, None)
            logger.info(f"[EngineRegistry] Unregistered engine under key '{clean_key}'.")

    def clear(self) -> None:
        """
        Clears all registered engines and active instances.
        Primary utility for unit testing and environment resets.
        """
        with self._lock:
            self._engines.clear()
            self._registered_engines.clear()
            logger.info("[EngineRegistry] Cleared all registered engines and active instances.")

    def initialize_all(self) -> None:
        """
        Instantiates and boots all registered engine classes.
        """
        with self._lock:
            logger.info(
                f"[EngineRegistry] Initializing {len(self._registered_engines)} registered engine class(es)..."
            )

            for key, engine_cls in self._registered_engines.items():
                if key not in self._engines:
                    try:
                        instance = engine_cls()
                        instance.engine_key = key
                        self._safe_initialize_instance(key, instance)
                        self._engines[key] = instance
                        logger.info(
                            f"[EngineRegistry] Engine '{key}' ({engine_cls.__name__}) successfully initialized."
                        )
                    except Exception as err:
                        logger.exception(
                            f"[EngineRegistry] Failed to instantiate or initialize engine '{key}': {err}"
                        )

            logger.info("[EngineRegistry] All registered engines initialization sequence complete.")

    def _safe_initialize_instance(self, key: str, instance: BaseEngine) -> None:
        """
        Safely invokes the .initialize() method on an engine instance.
        """
        if hasattr(instance, "initialize") and callable(instance.initialize):
            try:
                instance.initialize()
            except Exception as err:
                logger.exception(f"[EngineRegistry] Error initializing engine instance '{key}': {err}")

    def get(self, key: str, fallback_key: str = "general") -> BaseEngine:
        """
        Retrieves an active engine instance by key with lazy loading and fallback support.
        """
        clean_key = key.strip().lower()
        clean_fallback = fallback_key.strip().lower()

        # 1. Return initialized instance if available
        if clean_key in self._engines:
            return self._engines[clean_key]

        # 2. Lazy-instantiate if class is registered
        if clean_key in self._registered_engines:
            with self._lock:
                if clean_key not in self._engines:
                    engine_cls = self._registered_engines[clean_key]
                    instance = engine_cls()
                    instance.engine_key = clean_key
                    self._safe_initialize_instance(clean_key, instance)
                    self._engines[clean_key] = instance
                return self._engines[clean_key]

        # 3. Fallback engine retrieval
        logger.warning(
            f"[EngineRegistry] Requested engine '{clean_key}' not found. Falling back to '{clean_fallback}'."
        )

        if clean_fallback in self._engines:
            return self._engines[clean_fallback]

        if clean_fallback in self._registered_engines:
            with self._lock:
                if clean_fallback not in self._engines:
                    fallback_cls = self._registered_engines[clean_fallback]
                    instance = fallback_cls()
                    instance.engine_key = clean_fallback
                    self._safe_initialize_instance(clean_fallback, instance)
                    self._engines[clean_fallback] = instance
                return self._engines[clean_fallback]

        raise EngineNotFoundError(
            f"EngineRegistry could not find engine for key '{clean_key}' nor fallback key '{clean_fallback}'."
        )

    def has(self, key: str) -> bool:
        """
        Checks whether an engine is registered under the specified key.
        """
        clean_key = key.strip().lower()
        return (clean_key in self._engines) or (clean_key in self._registered_engines)

    def count(self) -> int:
        """
        Returns total count of registered/active engines.
        """
        return len(set(self._engines.keys()).union(set(self._registered_engines.keys())))

    def list_keys(self) -> List[str]:
        """
        Returns list of all registered domain engine keys.
        """
        return list(set(self._engines.keys()).union(set(self._registered_engines.keys())))

    def health_check_all(self) -> Dict[str, bool]:
        """
        Executes individual health checks across all active instantiated engines.
        """
        health_status: Dict[str, bool] = {}
        for key, engine in self._engines.items():
            try:
                if hasattr(engine, "health_check") and callable(engine.health_check):
                    health_status[key] = bool(engine.health_check())
                else:
                    health_status[key] = True
            except Exception as err:
                logger.error(f"[EngineRegistry] Health check failed for engine '{key}': {err}")
                health_status[key] = False

        return health_status


# Global singleton instance export
registry = EngineRegistry()