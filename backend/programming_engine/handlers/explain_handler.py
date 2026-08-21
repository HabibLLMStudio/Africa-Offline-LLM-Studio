"""
============================================================
Africa Offline LLM Studio
Professional Programming Explain Handler
============================================================

Module:
    backend/programming_engine/handlers/explain_handler.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Prepare structured programming-explanation requests
    for the local LLM execution layer.

Architecture:

    ProgrammingRouter
            |
            v
    ProgrammingExplainHandler
            |
            v
    Prepared Explanation Request
            |
            v
    LLM Execution Layer

Responsibilities:
    1. Validate programming-explanation requests.
    2. Normalize the detected programming language.
    3. Validate supported programming languages.
    4. Build a structured explanation prompt.
    5. Return a stable handler response.
    6. Remain independent of LLM execution.

Non-responsibilities:
    - Do not execute user code.
    - Do not compile user code.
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

HANDLER_NAME = "programming_explain_handler"
HANDLER_VERSION = "1.0.0"
OPERATION = "explain"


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

def build_explain_prompt(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> str:
    """
    Build a structured programming-explanation prompt.

    Parameters
    ----------
    question:
        User's programming question, source code, or code
        explanation request.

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
    execute code or call the LLM.
    """

    if language:
        language_instruction = (
            f"The programming language is {language}."
        )
    else:
        language_instruction = (
            "The programming language was not explicitly "
            "specified. Identify the programming language "
            "from the supplied code or request when possible."
        )

    return f"""
You are a professional programming explanation assistant.

{language_instruction}

Your task is to explain the programming code, concept,
error-free behavior, or programming request supplied by
the user accurately and clearly.

Follow these requirements:

1. Explain what the supplied code or programming request
   does.

2. Explain the important parts step by step where
   appropriate.

3. Explain important variables, functions, classes, methods,
   statements, operators, and data structures where
   relevant.

4. Explain the flow of execution where appropriate.

5. Identify and explain the important programming concepts
   involved.

6. Explain the purpose of important sections of the code.

7. Use technically accurate terminology.

8. Use clear and understandable language.

9. Adapt the depth of the explanation to the complexity of
   the supplied code or request.

10. Do not unnecessarily rewrite the entire code.

11. If a short example would improve understanding, provide
    one where appropriate.

12. If an issue or error is clearly visible in the supplied
    code, identify it and explain it accurately.

13. Do not invent errors, program behavior, dependencies,
    files, APIs, databases, or execution results that are
    not supported by the supplied information.

14. If the supplied code is incomplete, clearly state what
    cannot be determined from the available information.

15. If the programming language cannot be determined with
    reasonable confidence, clearly state that limitation.

16. If the request is ambiguous, make a reasonable
    assumption and state the assumption clearly.

17. Distinguish between facts directly supported by the
    supplied code and reasonable interpretations.

18. Do not claim that the code was executed, compiled,
    tested, benchmarked, or verified unless that actually
    occurred.

19. Focus on the supplied programming code, concept, or
    question.

20. Keep the explanation structured and practical.

User Programming Question / Code:

------------------------------------------------------------

{question}

------------------------------------------------------------

Provide a clear, technically accurate programming
explanation.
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
    Build a standardized explanation-handler error response.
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

def handle_explain(
    question: str,
    language: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Prepare a programming-explanation request.

    This function does not execute the LLM, user code,
    compiler, tests, or external services.

    Parameters
    ----------
    question:
        User's programming question or source code.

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
            "No programming explanation request was provided."
        )

    request = str(question).strip()

    if not request:
        return _error_response(
            "Empty programming explanation request.",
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
    # Build explanation prompt
    # --------------------------------------------------------

    prompt = build_explain_prompt(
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

programming_explain_handler = handle_explain

explain = handle_explain

explain_code = handle_explain


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":

    test_cases = (
        (
            """
def add_numbers(a, b):
    return a + b
""".strip(),
            "python",
        ),
        (
            """
const total = price * quantity;
console.log(total);
""".strip(),
            "javascript",
        ),
        (
            """
public class Main {
    public static void main(String[] args) {
        System.out.println("Hello");
    }
}
""".strip(),
            "java",
        ),
        (
            """
SELECT id, name
FROM users
WHERE status = 'active';
""".strip(),
            "sql",
        ),
        (
            "Explain how functions work.",
            None,
        ),
        (
            "",
            "python",
        ),
        (
            "Explain this Rust code.",
            "rust",
        ),
    )

    print()
    print("=" * 70)
    print("PROGRAMMING EXPLAIN HANDLER TEST")
    print("=" * 70)

    for question, language in test_cases:

        print()
        print("-" * 70)
        print("Question:", repr(question))
        print("Language:", language)
        print("-" * 70)

        result = handle_explain(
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
    print("EXPLAIN HANDLER TEST COMPLETED")
    print("=" * 70)