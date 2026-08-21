"""
============================================================
Africa Offline LLM Studio
Professional Programming Review Handler
============================================================

Module:
    backend/programming_engine/handlers/review_handler.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Prepare structured programming code-review requests for
    the local LLM execution layer.

Architecture:

    ProgrammingRouter
            |
            v
    ProgrammingReviewHandler
            |
            v
    Prepared Review Request
            |
            v
    LLM Execution Layer

Responsibilities:
    1. Validate programming review requests.
    2. Normalize programming languages.
    3. Validate supported languages.
    4. Build structured review prompts.
    5. Return a standardized handler response.
    6. Remain independent of LLM execution.

Non-responsibilities:
    - Do not execute user code.
    - Do not compile user code.
    - Do not run benchmarks.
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

HANDLER_NAME = "programming_review_handler"
HANDLER_VERSION = "1.0.0"
OPERATION = "review"


# ============================================================
# SUPPORTED LANGUAGES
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

def build_review_prompt(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> str:
    """
    Build a structured programming code-review prompt.

    This function prepares instructions only. It does not
    execute or analyze the supplied code itself.
    """

    if language:
        language_instruction = (
            f"The programming language is {language}."
        )
    else:
        language_instruction = (
            "The programming language was not explicitly "
            "specified. Identify the language from the "
            "supplied code when possible."
        )

    return f"""
You are a professional programming code-review assistant.

{language_instruction}

Your task is to review the programming code or programming
request supplied by the user and provide a practical,
technically accurate code review.

Follow these requirements:

1. Review the code for correctness and potential bugs.

2. Evaluate code readability and clarity.

3. Evaluate variable, function, class, method, and module
   naming where applicable.

4. Evaluate code organization and overall structure.

5. Identify unnecessary complexity where clearly present.

6. Identify possible performance problems where relevant.

7. Identify possible security problems where relevant.

8. Identify language-specific best-practice issues.

9. Identify maintainability concerns.

10. Identify duplicated, redundant, or unnecessary code
    where clearly present.

11. Explain each important issue clearly.

12. Classify significant findings where appropriate as:

    - CRITICAL: serious security, data-loss, or correctness risk.
    - HIGH: likely to cause incorrect behavior or significant problems.
    - MEDIUM: meaningful reliability, maintainability, or performance concern.
    - LOW: minor improvement or non-critical concern.
    - INFO: optional recommendation or observation.

13. Clearly distinguish between:

    - confirmed defects,
    - likely problems,
    - potential or context-dependent concerns,
    - recommendations.

14. Provide corrected or improved code snippets when useful.

15. Do not unnecessarily rewrite the entire application.

16. Preserve the user's intended functionality unless an
    identified problem requires a change.

17. If the code is incomplete, clearly state what is missing.

18. Do not invent external files, packages, databases, APIs,
    configuration, services, or dependencies that were not
    supplied.

19. Do not claim that the code was executed, compiled,
    tested, benchmarked, profiled, or verified unless that
    actually occurred.

20. If the programming language cannot be determined with
    reasonable confidence, clearly state that limitation.

21. Distinguish confirmed issues from potential or
    context-dependent concerns.

22. Avoid criticizing stylistic choices as errors unless
    they materially affect readability, maintainability,
    correctness, security, or project conventions.

23. Keep the review practical and focused on the supplied
    code or request.

User Programming Code / Review Request:

------------------------------------------------------------

{question}

------------------------------------------------------------

Provide a clear and technically accurate code review.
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
    Build a standardized handler error response.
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

def handle_review(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Prepare a programming code-review request.

    This function does not execute the LLM, compile code,
    execute code, benchmark code, or modify project files.
    """

    # --------------------------------------------------------
    # Validate request
    # --------------------------------------------------------

    if question is None:
        return _error_response(
            "No programming review request was provided."
        )

    request = str(question).strip()

    if not request:
        return _error_response(
            "Empty programming review request.",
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
    # Build prompt
    # --------------------------------------------------------

    prompt = build_review_prompt(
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

programming_review_handler = handle_review

review = handle_review


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":

    test_question = """
def calculate_total(price, quantity):
    return price * quantity
""".strip()

    result = handle_review(
        question=test_question,
        language="python",
    )

    print()
    print("=" * 70)
    print("PROGRAMMING REVIEW HANDLER TEST")
    print("=" * 70)

    print()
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

    print()
    print("Prompt:")
    print(result.get("prompt"))

    print()
    print("=" * 70)
    print("REVIEW HANDLER TEST COMPLETED")
    print("=" * 70)