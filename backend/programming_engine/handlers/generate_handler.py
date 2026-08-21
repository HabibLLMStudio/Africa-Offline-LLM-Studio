"""
============================================================
Africa Offline LLM Studio
Professional Programming Generation Handler
============================================================

Module:
    backend/programming_engine/handlers/generate_handler.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Prepare structured programming-code generation requests
    for the local LLM execution layer.

Architecture:

    ProgrammingRouter
            |
            v
    ProgrammingGenerateHandler
            |
            v
    Prepared Generation Request
            |
            v
    LLM Execution Layer

Responsibilities:
    1. Validate programming-generation requests.
    2. Normalize the detected programming language.
    3. Validate supported programming languages.
    4. Build a structured generation prompt.
    5. Return a stable handler response.
    6. Remain independent of LLM execution.

Non-responsibilities:
    - Do not execute generated code.
    - Do not compile generated code.
    - Do not run tests.
    - Do not modify project files.
    - Do not call the LLM directly.
    - Do not perform language detection.
    - Do not perform programming-operation detection.

Design principles:
    - Deterministic behavior.
    - Offline-compatible.
    - Defensive validation.
    - Stable response contract.
    - Separation of concerns.
    - Safe ProgrammingRouter integration.
    - No execution side effects.
============================================================
"""

from __future__ import annotations

from typing import Any, Dict, Optional


# ============================================================
# HANDLER METADATA
# ============================================================

HANDLER_NAME = "programming_generate_handler"
HANDLER_VERSION = "1.0.0"
OPERATION = "generate"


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
# PROMPT BUILDER
# ============================================================

def build_generate_prompt(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> str:
    """
    Build a structured programming-code generation prompt.

    Parameters
    ----------
    question:
        User's programming request.

    language:
        Detected programming language, if available.

    **kwargs:
        Reserved for future prompt configuration.

    Returns
    -------
    str
        Structured prompt ready for the LLM execution layer.

    Notes
    -----
    This function prepares instructions only. It does not
    execute generated code or call the LLM.
    """

    if language:
        language_instruction = (
            f"The required programming language is {language}."
        )
    else:
        language_instruction = (
            "No programming language was explicitly specified. "
            "Determine the most appropriate programming language "
            "from the user's request when possible."
        )

    return f"""
You are a professional programming code-generation assistant.

{language_instruction}

Your task is to generate a correct, clear, maintainable, and
practical programming solution for the user's request.

Follow these requirements:

1. Understand the user's actual programming requirement before
   generating the solution.

2. Generate correct and executable code where appropriate.

3. Follow established best practices for the selected
   programming language.

4. Use clear, meaningful, and consistent names for variables,
   functions, classes, methods, and other identifiers.

5. Keep the implementation clean, maintainable, and
   reasonably efficient.

6. Avoid unnecessary complexity.

7. Avoid unnecessary external dependencies.

8. Do not invent external files, packages, databases, APIs,
   configuration, services, or environment variables unless
   they are required and clearly identified as assumptions.

9. Include necessary comments only where they improve
   understanding.

10. Preserve the user's intended functionality.

11. If the request involves an existing codebase, do not
    unnecessarily rewrite unrelated components.

12. If important information is missing, make a reasonable
    assumption and state it clearly.

13. If multiple implementation approaches are possible,
    prefer the simplest appropriate professional solution.

14. Include important setup, installation, configuration, or
    usage instructions when they are genuinely required.

15. Explain the important parts of the generated solution
    briefly and clearly.

16. Do not claim that the generated code was executed,
    compiled, tested, benchmarked, or verified unless that
    actually occurred.

17. Do not claim that external services, packages, databases,
    files, or APIs are available unless their availability
    was established by the user or execution environment.

18. Keep the response focused on the user's programming task.

User Programming Request:

------------------------------------------------------------

{question}

------------------------------------------------------------

Provide the programming solution and a concise explanation.
""".strip()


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
    Build a standardized generation-handler error response.
    """

    return {
        "status": "error",
        "is_programming": True,
        "prepared": False,
        "handled_by_specialized_handler": True,
        "handler": HANDLER_NAME,
        "handler_version": HANDLER_VERSION,
        "operation": OPERATION,
        "language": language,
        "request": request,
        "prompt": None,
        "model_execution": False,
        "message": message,
    }


# ============================================================
# MAIN HANDLER
# ============================================================

def handle_generate(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Prepare a programming-code generation request.

    This function does not execute the LLM, generated code,
    compiler, tests, or external services.

    Parameters
    ----------
    question:
        User's programming-generation request.

    language:
        Programming language detected by the programming
        language detector.

    **kwargs:
        Additional options reserved for future integration.

    Returns
    -------
    Dict[str, Any]
        Standardized programming-handler response.
    """

    # --------------------------------------------------------
    # Validate request
    # --------------------------------------------------------

    if question is None:
        return _error_response(
            "No programming generation request was provided."
        )

    request = str(question).strip()

    if not request:
        return _error_response(
            "Empty programming generation request.",
            request=request,
        )

    # --------------------------------------------------------
    # Normalize language
    # --------------------------------------------------------

    normalized_language: Optional[str] = None

    if language is not None:
        normalized_language = str(language).strip().lower()

        if not normalized_language:
            normalized_language = None

    # --------------------------------------------------------
    # Validate language
    # --------------------------------------------------------

    if (
        normalized_language is not None
        and normalized_language not in SUPPORTED_LANGUAGES
    ):
        return _error_response(
            (
                "Unsupported programming language: "
                f"{normalized_language}"
            ),
            language=normalized_language,
            request=request,
        )

    # --------------------------------------------------------
    # Build generation prompt
    # --------------------------------------------------------

    prompt = build_generate_prompt(
        question=request,
        language=normalized_language,
        **kwargs,
    )

    # --------------------------------------------------------
    # Standardized success response
    # --------------------------------------------------------

    return {
        "status": "ready_for_llm",
        "is_programming": True,
        "prepared": True,
        "handled_by_specialized_handler": True,
        "handler": HANDLER_NAME,
        "handler_version": HANDLER_VERSION,
        "operation": OPERATION,
        "language": normalized_language,
        "request": request,
        "prompt": prompt,
        "model_execution": False,
        "message": None,
    }


# ============================================================
# PUBLIC ALIASES
# ============================================================

programming_generate_handler = handle_generate

generate = handle_generate

generate_code = handle_generate


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":

    test_cases = (
        (
            "Create a Python calculator that supports addition, "
            "subtraction, multiplication, and division.",
            "python",
        ),
        (
            "Create a PHP login form with secure password handling.",
            "php",
        ),
        (
            "Write a C++ program that sorts a list of integers.",
            "cpp",
        ),
        (
            "Create a JavaScript function that validates an email address.",
            "javascript",
        ),
        (
            "Create a simple web page with a navigation menu.",
            "html",
        ),
        (
            "Create a responsive card layout.",
            "css",
        ),
        (
            "Write a SQL query that returns active users.",
            "sql",
        ),
        (
            "Create something useful.",
            None,
        ),
        (
            "",
            "python",
        ),
        (
            "Create a Rust web server.",
            "rust",
        ),
    )

    print()
    print("=" * 70)
    print("PROGRAMMING GENERATION HANDLER TEST")
    print("=" * 70)

    for question, language in test_cases:

        print()
        print("-" * 70)
        print("Question:", repr(question))
        print("Language:", language)
        print("-" * 70)

        result = handle_generate(
            question=question,
            language=language,
        )

        print("Status:", result.get("status"))
        print("Programming:", result.get("is_programming"))
        print("Prepared:", result.get("prepared"))
        print("Specialized:", result.get(
            "handled_by_specialized_handler"
        ))
        print("Handler:", result.get("handler"))
        print("Version:", result.get("handler_version"))
        print("Operation:", result.get("operation"))
        print("Language:", result.get("language"))
        print("Model execution:", result.get("model_execution"))
        print("Message:", result.get("message"))

        if result.get("prompt"):
            print()
            print("Prompt:")
            print(result["prompt"])

    print()
    print("=" * 70)
    print("GENERATION HANDLER TEST COMPLETED")
    print("=" * 70)