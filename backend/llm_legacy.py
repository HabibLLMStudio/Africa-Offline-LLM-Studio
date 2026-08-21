"""
LOCAL LLM STUDIO
Offline Inference Engine Bridge

Module:
backend/llm.py

Author:
Habib Aliyu Yunus

Challenge:
Africa Deep Tech Laptop LLM Challenge 2026

Description:
Provides the Python bridge between the Local LLM Studio
backend and the local Ollama inference service.

Responsibilities:
- Communicate with the local Ollama API
- Select the configured local model
- Submit engineered prompts
- Return generated text
- Handle HTTP and transport failures safely
- Provide deterministic context extraction helpers
- Remain completely offline at runtime

Architecture:

Application
    ↓
Backend
    ↓
backend/llm.py
    ↓
Ollama HTTP API
    ↓
Local Model
"""

from __future__ import annotations

import logging
import os
import re
from typing import Optional

import httpx


# =========================================================
# LOGGING
# =========================================================

logger = logging.getLogger("LocalLLMStudio.LLMEngine")


# =========================================================
# CONFIGURATION
# =========================================================

OLLAMA_URL = os.getenv(
    "OLLAMA_URL",
    "http://127.0.0.1:11434/api/generate",
)

# This model has been verified to exist in the local
# Ollama installation.
DEFAULT_MODEL = os.getenv(
    "DEFAULT_MODEL",
    "qwen2-math:1.5b",
)

HTTP_TIMEOUT = float(
    os.getenv(
        "OLLAMA_TIMEOUT",
        "90.0",
    )
)


# =========================================================
# HTTP CLIENT
# =========================================================

# Persistent HTTP client for efficient local inference.
#
# This avoids creating a new HTTP connection for every
# request during the lifetime of the backend process.

http_client = httpx.Client(
    timeout=HTTP_TIMEOUT,
)


# =========================================================
# DETERMINISTIC CONTEXT EXTRACTION
# =========================================================

def _extract_answer_from_context(
    question: str,
    context: str,
) -> str:
    """
    Extract a concise direct answer from retrieved
    educational context.

    This deterministic helper is intended for simple
    definition-style questions. It returns an empty string
    when no supported answer can be extracted, allowing
    the application to fall back to the local LLM.
    """

    if not isinstance(question, str):
        return ""

    if not isinstance(context, str):
        return ""

    question_clean = " ".join(
        question.split()
    ).strip()

    context_clean = " ".join(
        context.split()
    ).strip()

    if not question_clean or not context_clean:
        return ""

    question_lower = question_clean.lower()
    context_lower = context_clean.lower()

    # -----------------------------------------------------
    # Complementary angles
    # -----------------------------------------------------

    if (
        "complementary" in question_lower
        and "complementary angles" in context_lower
    ):
        match = re.search(
            r"two angles\s+that\s+add\s+up\s+to\s+90[°º]?",
            context_clean,
            re.IGNORECASE,
        )

        if match:
            return (
                "Complementary angles are two angles "
                "that add up to 90°."
            )

    # -----------------------------------------------------
    # Supplementary angles
    # -----------------------------------------------------

    if (
        "supplementary" in question_lower
        and "supplementary angles" in context_lower
    ):
        match = re.search(
            r"two angles\s+that\s+add\s+up\s+to\s+180[°º]?",
            context_clean,
            re.IGNORECASE,
        )

        if match:
            return (
                "Supplementary angles are two angles "
                "that add up to 180°."
            )

    # -----------------------------------------------------
    # Right angle
    # -----------------------------------------------------

    if (
        "right angle" in question_lower
        and (
            "90°" in context_clean
            or "90º" in context_clean
            or "90 degrees" in context_lower
            or "90" in context_lower
        )
    ):
        return (
            "A right angle is an angle "
            "that measures 90°."
        )

    # -----------------------------------------------------
    # Straight angle
    # -----------------------------------------------------

    if (
        "straight angle" in question_lower
        and (
            "180°" in context_clean
            or "180º" in context_clean
            or "180 degrees" in context_lower
            or "180" in context_lower
        )
    ):
        return (
            "A straight angle is an angle "
            "that measures 180°."
        )

    # -----------------------------------------------------
    # No deterministic match
    # -----------------------------------------------------

    return ""


# =========================================================
# LOCAL OLLAMA INFERENCE
# =========================================================

def answer_chat_question(
    structured_prompt: str,
    model_name: Optional[str] = None,
) -> str:
    """
    Send a prompt to the local Ollama inference service.

    Parameters
    ----------
    structured_prompt:
        The engineered prompt supplied to the local model.

    model_name:
        Optional model override. If omitted, DEFAULT_MODEL
        is used.

    Returns
    -------
    str
        Generated model response or a user-friendly
        error message.
    """

    if not isinstance(structured_prompt, str):
        raise TypeError(
            "structured_prompt must be a string."
        )

    if not structured_prompt.strip():
        raise ValueError(
            "structured_prompt cannot be empty."
        )

    selected_model = (
        model_name.strip()
        if isinstance(model_name, str)
        and model_name.strip()
        else DEFAULT_MODEL
    )

    payload = {
        "model": selected_model,
        "prompt": structured_prompt,
        "stream": False,
        "options": {
            "num_predict": 1024,
            "temperature": 0.2,
            "top_k": 40,
            "top_p": 0.9,
            "repeat_penalty": 1.15,
        },
    }

    try:
        logger.info(
            "Dispatching inference request to local "
            "Ollama model: %s",
            selected_model,
        )

        response = http_client.post(
            OLLAMA_URL,
            json=payload,
        )

        response.raise_for_status()

        data = response.json()

        if not isinstance(data, dict):
            logger.error(
                "Ollama returned an invalid JSON object."
            )

            return (
                "Internal inference error: "
                "The local engine returned an invalid "
                "response format."
            )

        output_text = data.get(
            "response",
            "",
        )

        if not isinstance(output_text, str):
            logger.error(
                "Ollama returned a non-string response field."
            )

            return (
                "Internal inference error: "
                "The local engine returned an invalid "
                "response format."
            )

        output_text = output_text.strip()

        if not output_text:
            logger.warning(
                "Local LLM returned an empty response."
            )

            return (
                "The offline engine processed the request "
                "but returned no text content."
            )

        logger.info(
            "Local inference completed successfully."
        )

        return output_text

    except httpx.HTTPStatusError as exc:
        logger.error(
            "Ollama returned HTTP status %s: %s",
            exc.response.status_code,
            exc.response.text,
        )

        return (
            "Error: Local engine execution failure "
            f"(HTTP {exc.response.status_code})."
        )

    except httpx.RequestError as exc:
        logger.error(
            "Unable to connect to Ollama at %s: %s",
            OLLAMA_URL,
            exc,
        )

        return (
            "System Status Alert: Cannot connect to the "
            "local offline engine. Please ensure that "
            "Ollama is running on this laptop."
        )

    except ValueError as exc:
        logger.error(
            "Failed to parse Ollama JSON response: %s",
            exc,
        )

        return (
            "Internal inference error: The local engine "
            "returned an invalid JSON response."
        )

    except Exception as exc:
        logger.exception(
            "Unexpected failure inside backend/llm.py."
        )

        return (
            "Internal inference error: "
            f"{exc}"
        )


# =========================================================
# CLIENT CLEANUP
# =========================================================

def close_llm_client() -> None:
    """
    Close the persistent HTTP client.

    This can be called during application shutdown.
    """

    try:
        http_client.close()

        logger.info(
            "Local LLM HTTP client closed successfully."
        )

    except Exception:
        logger.exception(
            "Failed to close local LLM HTTP client."
        )


# =========================================================
# PUBLIC EXPORTS
# =========================================================

__all__ = [
    "OLLAMA_URL",
    "DEFAULT_MODEL",
    "HTTP_TIMEOUT",
    "answer_chat_question",
    "close_llm_client",
]