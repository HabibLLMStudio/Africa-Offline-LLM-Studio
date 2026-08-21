"""
Local LLM Studio
Application Settings

Centralized application configuration for Local LLM Studio.

This module contains application-wide settings that should be
shared by the API, orchestrator, engines, and local LLM layer.

Environment variables may be introduced here later when
deployment-specific configuration is required.
"""

from __future__ import annotations


# ============================================================================
# APPLICATION
# ============================================================================

APP_NAME: str = "Local LLM Studio"
APP_VERSION: str = "2.0.0"
APP_MODE: str = "offline-first"

PROJECT_NAME: str = (
    "Africa Deep Tech Laptop LLM Challenge 2026"
)


# ============================================================================
# LOCAL LLM
# ============================================================================

OLLAMA_BASE_URL: str = "http://127.0.0.1:11434"

OLLAMA_DEFAULT_MODEL: str = "llama3.2:1b"

OLLAMA_REQUEST_TIMEOUT: int = 120


# ============================================================================
# API
# ============================================================================

API_PREFIX: str = "/api"

API_TITLE: str = APP_NAME

API_DESCRIPTION: str = (
    "Africa-focused offline-first AI workspace "
    "for laptop deployment."
)


# ============================================================================
# RUNTIME
# ============================================================================

DEBUG: bool = False


# ============================================================================
# VERSION INFORMATION
# ============================================================================

CONFIG_VERSION: str = "1.0.0"