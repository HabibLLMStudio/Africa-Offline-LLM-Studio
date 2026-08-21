"""
========================================================
Local LLM Studio
Central Request Router

File:
    backend/core/router.py

Purpose:
    Performs lightweight first-stage classification of
    user requests and determines which specialized engine
    should handle the request.

Supported routes:
    - programming
    - mathematics
    - translation
    - education
    - general

Design principles:
    - Deterministic
    - Lightweight
    - Offline-first
    - No LLM dependency
    - Easy to extend
    - Stable public interface

The public entry point is:

    detect_route(message: str) -> str
========================================================
"""

from __future__ import annotations

import re
from collections.abc import Mapping, Sequence


# ========================================================
# Route Names
# ========================================================

ROUTE_PROGRAMMING = "programming"
ROUTE_MATHEMATICS = "mathematics"
ROUTE_TRANSLATION = "translation"
ROUTE_EDUCATION = "education"
ROUTE_GENERAL = "general"

SUPPORTED_ROUTES: tuple[str, ...] = (
    ROUTE_PROGRAMMING,
    ROUTE_MATHEMATICS,
    ROUTE_TRANSLATION,
    ROUTE_EDUCATION,
    ROUTE_GENERAL,
)


# ========================================================
# Routing Keywords
# ========================================================

PROGRAMMING_KEYWORDS: tuple[str, ...] = (
    "python",
    "javascript",
    "typescript",
    "java",
    "c++",
    "c#",
    "php",
    "ruby",
    "go programming",
    "golang",
    "rust",
    "program",
    "programming",
    "code",
    "coding",
    "debug",
    "debugging",
    "function",
    "class",
    "algorithm",
    "syntax",
    "api",
    "database",
    "sql",
    "html",
    "css",
    "json",
    "xml",
    "variable",
    "loop",
    "array",
    "object",
    "exception",
    "error",
)


MATHEMATICS_KEYWORDS: tuple[str, ...] = (
    "mathematics",
    "mathematical",
    "math",
    "algebra",
    "equation",
    "calculate",
    "calculation",
    "solve",
    "quadratic",
    "fraction",
    "percentage",
    "ratio",
    "proportion",
    "probability",
    "statistics",
    "geometry",
    "trigonometry",
    "derivative",
    "differentiation",
    "integral",
    "integration",
    "factorize",
    "factorise",
    "hcf",
    "lcm",
    "prime number",
    "prime numbers",
    "prime factor",
    "prime factors",
    "place value",
    "mean",
    "median",
    "mode",
    "perimeter",
    "area",
    "volume",
    "angle",
    "angles",
    "matrix",
    "matrices",
)


TRANSLATION_KEYWORDS: tuple[str, ...] = (
    "translate",
    "translation",
    "translate to",
    "translate into",
    "translation of",
    "hausa",
    "yoruba",
    "igbo",
    "fulfulde",
    "kanuri",
    "english to hausa",
    "english to yoruba",
    "english to igbo",
    "hausa to english",
    "yoruba to english",
    "igbo to english",
)


EDUCATION_KEYWORDS: tuple[str, ...] = (
    # General educational requests
    "lesson",
    "lesson note",
    "scheme of work",
    "scheme of works",
    "teach me",
    "explain",
    "explanation",
    "teacher",
    "student",
    "school",
    "school subject",

    # Nigerian education context
    "waec",
    "neco",
    "jamb",
    "exam",
    "examination",
    "primary",
    "primary school",
    "secondary",
    "secondary school",
    "junior secondary",
    "senior secondary",
    "jss",
    "sss",
    "tutor",
    "tutoring",
    "homework",
    "assignment",
    "classwork",
    "revision",
    "study",
    "curriculum",

    # Science and educational subjects
    "photosynthesis",
    "biology",
    "chemistry",
    "physics",
    "science",
    "cell",
    "respiration",
    "ecosystem",
    "plant",
    "human body",
    "force",
    "energy",
    "wave",
    "atom",
    "molecule",
    "periodic table",
    "reaction",
)


# ========================================================
# Route Configuration
# ========================================================

ROUTE_KEYWORDS: Mapping[str, Sequence[str]] = {
    ROUTE_PROGRAMMING: PROGRAMMING_KEYWORDS,
    ROUTE_MATHEMATICS: MATHEMATICS_KEYWORDS,
    ROUTE_TRANSLATION: TRANSLATION_KEYWORDS,
    ROUTE_EDUCATION: EDUCATION_KEYWORDS,
}


# ========================================================
# Route Priority
# ========================================================
#
# Used when two or more routes receive the same score.
#
# Example:
#
#     "Explain Python programming"
#
# contains both:
#     - education signal: "explain"
#     - programming signals: "python", "programming"
#
# Programming wins because the request is explicitly
# programming-related.
# ========================================================

ROUTE_PRIORITY: tuple[str, ...] = (
    ROUTE_TRANSLATION,
    ROUTE_PROGRAMMING,
    ROUTE_MATHEMATICS,
    ROUTE_EDUCATION,
    ROUTE_GENERAL,
)


# ========================================================
# Text Normalization
# ========================================================

def _normalize_message(message: str) -> str:
    """
    Normalize a user message before route detection.

    Args:
        message:
            Raw user input.

    Returns:
        Lowercase normalized text.

    Raises:
        TypeError:
            If message is not a string.
    """

    if not isinstance(message, str):
        raise TypeError("message must be a string")

    return " ".join(
        message.lower().strip().split()
    )


# ========================================================
# Keyword Matching
# ========================================================

def _keyword_matches(
    text: str,
    keyword: str,
) -> bool:
    """
    Determine whether a keyword or phrase occurs in text.

    Word-boundary matching prevents accidental matches
    such as:

        "java" matching "javascript"

    while still supporting programming symbols such as:

        c++
        c#
    """

    escaped_keyword = re.escape(
        keyword.lower()
    )

    pattern = rf"(?<!\w){escaped_keyword}(?!\w)"

    return re.search(
        pattern,
        text,
        re.IGNORECASE,
    ) is not None


def _count_keyword_matches(
    text: str,
    keywords: Sequence[str],
) -> int:
    """
    Count distinct routing keywords matched in a message.
    """

    return sum(
        1
        for keyword in keywords
        if _keyword_matches(
            text,
            keyword,
        )
    )


# ========================================================
# Route Scoring
# ========================================================

def _score_routes(
    text: str,
) -> dict[str, int]:
    """
    Calculate routing scores for all specialized routes.
    """

    return {
        route: _count_keyword_matches(
            text,
            keywords,
        )
        for route, keywords in ROUTE_KEYWORDS.items()
    }


# ========================================================
# Best Route Selection
# ========================================================

def _select_best_route(
    scores: Mapping[str, int],
) -> str:
    """
    Select the highest-scoring route.

    Route priority resolves ties deterministically.
    """

    highest_score = max(
        scores.values(),
        default=0,
    )

    if highest_score <= 0:
        return ROUTE_GENERAL

    for route in ROUTE_PRIORITY:
        if scores.get(route, 0) == highest_score:
            return route

    return ROUTE_GENERAL


# ========================================================
# Public Router API
# ========================================================

def detect_route(message: str) -> str:
    """
    Detect the most appropriate engine route.

    The router performs deterministic keyword-based
    classification. It does not call an LLM.

    Args:
        message:
            User's request.

    Returns:
        One of:

            programming
            mathematics
            translation
            education
            general

    Raises:
        TypeError:
            If message is not a string.
    """

    text = _normalize_message(message)

    if not text:
        return ROUTE_GENERAL

    scores = _score_routes(text)

    return _select_best_route(scores)


__all__ = [
    "ROUTE_PROGRAMMING",
    "ROUTE_MATHEMATICS",
    "ROUTE_TRANSLATION",
    "ROUTE_EDUCATION",
    "ROUTE_GENERAL",
    "SUPPORTED_ROUTES",
    "detect_route",
]