"""
============================================================
Africa Offline LLM Studio
Programming Engine Constants
============================================================

Module:
    backend/programming_engine/constants.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Centralized constants shared by the Programming Engine.
============================================================
"""

from __future__ import annotations


# ============================================================
# SUPPORTED PROGRAMMING LANGUAGES
# ============================================================

SUPPORTED_LANGUAGES = frozenset(
    {
        "python",
        "javascript",
        "java",
        "cpp",
        "php",
        "html",
        "css",
        "sql",
    }
)


# ============================================================
# SUPPORTED PROGRAMMING OPERATIONS
# ============================================================

PROGRAMMING_OPERATIONS = frozenset(
    {
        "generate",
        "explain",
        "debug",
        "review",
    }
)


# ============================================================
# ENGINE METADATA
# ============================================================

PROGRAMMING_ENGINE_NAME = "programming_engine"

PROGRAMMING_ENGINE_VERSION = "1.0.0"