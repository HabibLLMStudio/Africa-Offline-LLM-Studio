"""
=========================================================
Africa Offline AI Studio

AI Core Orchestration Package Interface

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Provides centralized, top-level exports for the AI execution framework,
orchestrators, registries, routers, and base engine primitives.
=========================================================
"""

from ai_core.ai_manager import AIManager, manager
from ai_core.base_engine import BaseEngine
from ai_core.engine_registry import EngineRegistry, registry
from ai_core.engine_router import EngineRouter, router
from ai_core.response_dispatcher import ResponseDispatcher, dispatcher

__all__ = [
    # Base Primitives
    "BaseEngine",
    # Service Classes
    "EngineRegistry",
    "EngineRouter",
    "AIManager",
    "ResponseDispatcher",
    # System Singletons
    "registry",
    "router",
    "manager",
    "dispatcher",
]