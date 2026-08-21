"""
=========================================================
Africa Offline AI Studio

Engine Router Service

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Intelligent query router responsible for selecting and retrieving target 
BaseEngine instances from EngineRegistry based on intent, subject domain,
difficulty, and explicit engine overrides.
=========================================================
"""

import logging
import threading
from typing import Dict, Optional

from config.router_aliases import DOMAIN_ALIASES, INTENT_ROUTE_MAP
from core.exceptions import EngineNotFoundError
from core.request import AIRequest

from ai_core.base_engine import BaseEngine
from ai_core.engine_registry import EngineRegistry, registry

logger = logging.getLogger(__name__)


class EngineRouter:
    """
    Thread-safe Singleton Engine Router providing dynamic engine selection
    and multi-vector request routing.
    """

    _instance: Optional["EngineRouter"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "EngineRouter":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._registry: EngineRegistry = registry
                cls._instance._domain_aliases: Dict[str, str] = DOMAIN_ALIASES.copy()
                cls._instance._intent_routes: Dict[str, str] = INTENT_ROUTE_MAP.copy()
            return cls._instance

    def __init__(self) -> None:
        # Attributes initialized once via __new__ singleton pattern
        pass

    def select_engine(self, request: AIRequest) -> BaseEngine:
        """
        Selects and retrieves the appropriate BaseEngine for a given AIRequest.

        Selection Resolution Order:
        1. Explicit Engine Override (`request.engine_override`)
        2. Subject + Intent Composite Route (`{subject}_{intent}`)
        3. Subject Domain Alias Route
        4. General Fallback Engine (`"general"`)

        Parameters
        ----------
        request : AIRequest
            Validated request object containing routing parameter fields.

        Returns
        -------
        BaseEngine
            Target engine instance from EngineRegistry.

        Raises
        ------
        EngineNotFoundError
            If no matching engine or fallback engine is available.
        """
        req_id = getattr(request, "id", "N/A")
        subject = str(getattr(request, "subject", "general")).strip().lower() or "general"
        intent = str(getattr(request, "intent", "general")).strip().lower() or "general"

        target_key = self._resolve_target_key(request, subject, intent)

        try:
            # Retrieve target engine from registry with fallback support
            selected_engine = self._registry.get(key=target_key, fallback_key="general")

            logger.info(
                f"[EngineRouter] Route Selected | "
                f"Request ID: {req_id} | "
                f"Subject: {subject} | "
                f"Intent: {intent} | "
                f"Engine: {selected_engine.engine_name}"
            )
            return selected_engine

        except EngineNotFoundError as err:
            logger.error(
                f"[EngineRouter] Route Resolution Failed | "
                f"Request ID: {req_id} | Target Key: '{target_key}' | "
                f"Fallback 'general' engine unavailable."
            )
            raise EngineNotFoundError(
                f"EngineRouter failed to select an engine for target key '{target_key}'."
            ) from err

    def route(self, request: AIRequest) -> BaseEngine:
        """
        Alias for select_engine() to maintain seamless backwards compatibility 
        with caller pipelines.
        """
        return self.select_engine(request)

    def _resolve_target_key(self, request: AIRequest, subject: str, intent: str) -> str:
        """
        Calculates the target engine key based on override, subject, and intent.
        """
        # 1. Check for explicit engine override
        if hasattr(request, "engine_override") and request.engine_override:
            override_key = str(request.engine_override).strip().lower()
            logger.info(f"[EngineRouter] Applying engine override: '{override_key}'")
            return override_key

        # 2. Check for Subject + Intent composite route (e.g. "mathematics_graph")
        composite_key = f"{subject}_{intent}"
        if composite_key in self._intent_routes:
            candidate_key = self._intent_routes[composite_key]
            if self._registry.has(candidate_key):
                return candidate_key

        # 3. Check for Subject Domain Alias route
        normalized_subject = self._domain_aliases.get(subject, subject)
        if self._registry.has(normalized_subject):
            return normalized_subject

        # 4. Default to normalized subject key (registry will fall back to 'general')
        return normalized_subject

    def add_alias(self, alias: str, canonical_subject: str) -> None:
        """
        Dynamically registers or overrides a domain alias at runtime.
        """
        with self._lock:
            clean_alias = alias.strip().lower()
            clean_canonical = canonical_subject.strip().lower()
            self._domain_aliases[clean_alias] = clean_canonical
            logger.info(
                f"[EngineRouter] Alias Registered | '{clean_alias}' -> '{clean_canonical}'"
            )

    def add_intent_route(self, subject: str, intent: str, target_engine_key: str) -> None:
        """
        Dynamically registers an intent-based composite route at runtime.
        """
        with self._lock:
            composite_key = f"{subject.strip().lower()}_{intent.strip().lower()}"
            clean_target = target_engine_key.strip().lower()
            self._intent_routes[composite_key] = clean_target
            logger.info(
                f"[EngineRouter] Intent Route Registered | '{composite_key}' -> '{clean_target}'"
            )


# Global singleton instance export
router = EngineRouter()