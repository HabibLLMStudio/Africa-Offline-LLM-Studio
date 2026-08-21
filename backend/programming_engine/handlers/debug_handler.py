"""
Africa Offline AI Studio
Programming Engine - Debug Handler

Provides the standardized debugging handler for programming
requests.

Responsibilities
----------------
- Validate and normalize debugging requests.
- Preserve the user's debugging question/code.
- Build a structured debugging instruction for the downstream LLM.
- Return a standardized handler response.
- Expose stable public aliases:
    debug
    handle_debug

This module does not execute code.
Actual model execution is handled by the programming engine
or downstream LLM orchestration layer.
"""

from __future__ import annotations

from typing import Any, Dict, Optional


# ============================================================
# MODULE METADATA
# ============================================================

HANDLER_NAME = "debug_handler"
HANDLER_VERSION = "1.0.0"
OPERATION = "debug"


# ============================================================
# PUBLIC HANDLER
# ============================================================

def debug(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Prepare a programming debugging request for the downstream LLM.

    Parameters
    ----------
    question:
        The user's debugging request.

    language:
        Optional programming language.

    **kwargs:
        Additional metadata supplied by the programming engine.

    Returns
    -------
    dict
        Standardized debugging-handler response.
    """

    # --------------------------------------------------------
    # Validate request
    # --------------------------------------------------------

    if not isinstance(question, str):
        return _error_response(
            "Debug request must be a string.",
            language=language,
            request=None,
        )

    question = question.strip()

    if not question:
        return _error_response(
            "Debug request cannot be empty.",
            language=language,
            request=question,
        )

    # --------------------------------------------------------
    # Normalize language
    # --------------------------------------------------------

    normalized_language = _normalize_language(language)

    # --------------------------------------------------------
    # Build debugging instruction
    # --------------------------------------------------------

    instruction = _build_debug_instruction(
        question=question,
        language=normalized_language,
    )

    # --------------------------------------------------------
    # Standardized response
    # --------------------------------------------------------

    return {
        "status": "ready_for_llm",
        "is_programming": True,
        "operation": OPERATION,
        "language": normalized_language,
        "request": question,
        "prompt": instruction,
        "handler": HANDLER_NAME,
        "handler_version": HANDLER_VERSION,
        "prepared_for_llm": True,
        "model_execution": False,
    }


# ============================================================
# NORMALIZATION
# ============================================================

def _normalize_language(language: Optional[str]) -> Optional[str]:
    """
    Normalize an optional programming-language value.
    """

    if language is None:
        return None

    if not isinstance(language, str):
        return None

    normalized = language.strip().lower()

    if not normalized:
        return None

    aliases = {
        "py": "python",
        "python3": "python",
        "js": "javascript",
        "node": "javascript",
        "nodejs": "javascript",
        "ts": "typescript",
        "c++": "cpp",
        "c plus plus": "cpp",
        "c#": "csharp",
        "c sharp": "csharp",
        "golang": "go",
        "rb": "ruby",
        "sh": "shell",
        "bash": "shell",
    }

    return aliases.get(normalized, normalized)


# ============================================================
# DEBUG INSTRUCTION BUILDER
# ============================================================

def _build_debug_instruction(
    question: str,
    language: Optional[str],
) -> str:
    """
    Build a structured debugging instruction for the downstream LLM.
    """

    if language:
        language_instruction = (
            f"The programming language is {language}."
        )
    else:
        language_instruction = (
            "The programming language was not explicitly "
            "specified. Determine it from the user's request "
            "or the supplied code."
        )

    return (
        "You are a professional programming debugging assistant.\n\n"
        f"{language_instruction}\n\n"
        "Debugging Task:\n"
        f"{question}\n\n"
        "Requirements:\n"
        "1. Identify the actual error or likely source of failure.\n"
        "2. Explain the cause of the problem clearly.\n"
        "3. Provide the corrected code where appropriate.\n"
        "4. Preserve the user's intended functionality.\n"
        "5. Follow established best practices for the "
        "identified programming language.\n"
        "6. Avoid introducing unnecessary dependencies.\n"
        "7. Check for syntax, logic, type, import, and runtime "
        "problems where applicable.\n"
        "8. Clearly distinguish confirmed errors from assumptions.\n"
        "9. Do not claim that code was executed or tested unless "
        "it was actually executed or tested.\n"
        "10. Keep the explanation clear, precise, and useful."
    )


# ============================================================
# ERROR RESPONSE
# ============================================================

def _error_response(
    message: str,
    *,
    language: Optional[str] = None,
    request: Optional[str] = None,
) -> Dict[str, Any]:
    """
    Build a standardized debugging-handler error response.
    """

    return {
        "status": "error",
        "is_programming": True,
        "operation": OPERATION,
        "language": language,
        "request": request,
        "message": message,
        "handler": HANDLER_NAME,
        "handler_version": HANDLER_VERSION,
        "prepared_for_llm": False,
        "model_execution": False,
    }


# ============================================================
# PUBLIC ALIAS
# ============================================================

handle_debug = debug


# ============================================================
# MODULE EXPORTS
# ============================================================

__all__ = [
    "debug",
    "handle_debug",
]


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":
    result = debug(
        question="Fix the syntax error in this Python function.",
        language="python",
    )

    print(result)