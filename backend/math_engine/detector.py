"""
============================================================
Africa Offline LLM Studio
Professional Mathematics Intent Detector
============================================================

Module:
    backend/math_engine/detector.py

Author:
    Habib Aliyu Yunus

Project:
    Africa Offline LLM Studio

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Version:
    1.1.0

Purpose:
    Deterministically detect mathematical requests before
    they reach the general-purpose LLM.

Responsibilities:
    1. Detect whether a user request is mathematical.
    2. Identify the mathematical intent.
    3. Extract or preserve the mathematical expression/request.
    4. Return a predictable detection contract.
    5. Support deterministic routing to MathRouter.
    6. Keep mathematical detection separate from computation.

Architecture:

    User Request
         |
         v
    MathDetector
         |
         +-----------------------------+
         |                             |
         v                             v
    Mathematics                    General Request
         |                             |
         v                             v
     MathRouter                  LLM Fallback
         |
         v
    Deterministic Solver

Important:
    MathDetector does NOT solve mathematics.

    It only performs:
        detection
        classification
        expression extraction

    Mathematical computation belongs to the deterministic
    mathematics engine and its specialized solvers.

Design Principles:
    - Deterministic
    - Offline-first
    - Predictable
    - Type-safe
    - Extensible
    - Defensive
    - Router-friendly
    - LLM-independent
    - Specialized-engine separation
============================================================
"""

from __future__ import annotations

import re
from typing import Dict, List, NamedTuple, Tuple, TypedDict


# ============================================================
# DETECTION CONTRACT
# ============================================================


class MathDetectionResult(TypedDict):
    """
    Standard result returned by MathDetector.detect().
    """

    is_math: bool
    intent: str
    expression: str
    confidence: float


# ============================================================
# INTERNAL KEYWORD RULE
# ============================================================


class KeywordRule(NamedTuple):
    """
    Internal representation of a compiled mathematics
    detection rule.
    """

    pattern: re.Pattern[str]
    intent: str


# ============================================================
# MATHEMATICS DETECTOR
# ============================================================


class MathDetector:
    """
    Professional deterministic mathematics intent detector.

    The detector is responsible only for recognizing
    mathematical requests and classifying their intent.

    It does NOT perform mathematical computation.

    Supported intents include:

        arithmetic
        solve
        simplify
        factor
        expand
        differentiate
        integrate
        geometry
        matrix
        statistics
        probability

    The resulting intent is intended to be consumed by
    backend.math_engine.math_router.
    """

    VERSION = "1.1.0"

    # ========================================================
    # OPERATION KEYWORDS
    # ========================================================

    OPERATION_KEYWORDS: Dict[str, Tuple[str, ...]] = {

        # ----------------------------------------------------
        # EQUATION SOLVING
        # ----------------------------------------------------

        "solve": (
            "find the value of x",
            "find the value of y",
            "find the value of z",
            "find the unknown",
            "determine the value of x",
            "determine the value of y",
            "determine the value of z",
            "determine x",
            "determine y",
            "determine z",
            "solve for",
            "find x",
            "find y",
            "find z",
            "solve",
        ),

        # ----------------------------------------------------
        # FACTORISATION
        # ----------------------------------------------------

        "factor": (
            "factorize",
            "factorise",
            "factor out",
            "factor",
        ),

        # ----------------------------------------------------
        # EXPANSION
        # ----------------------------------------------------

        "expand": (
            "expand the brackets",
            "expand the expression",
            "expand expression",
            "expand",
        ),

        # ----------------------------------------------------
        # DIFFERENTIATION
        # ----------------------------------------------------

        "differentiate": (
            "differentiate with respect to",
            "find the derivative of",
            "find the derivative",
            "derivative of",
            "differentiate",
            "derivative",
        ),

        # ----------------------------------------------------
        # INTEGRATION
        # ----------------------------------------------------

        "integrate": (
            "integrate with respect to",
            "indefinite integral of",
            "indefinite integral",
            "definite integral of",
            "definite integral",
            "integral of",
            "integrate",
            "integration",
        ),

        # ----------------------------------------------------
        # SIMPLIFICATION
        # ----------------------------------------------------

        "simplify": (
            "simplify the expression",
            "simplify expression",
            "reduce to lowest terms",
            "simplify",
            "reduce",
        ),

        # ----------------------------------------------------
        # GEOMETRY
        #
        # IMPORTANT:
        # "circumference" is explicitly included because it
        # must route to the geometry engine.
        # ----------------------------------------------------

        "geometry": (

            # Operations
            "surface area of",
            "surface area",
            "area of",
            "perimeter of",
            "perimeter",
            "circumference of",
            "circumference",
            "volume of",
            "volume",

            # Measurements
            "diameter",
            "radius",
            "hypotenuse",

            # Shapes
            "triangle",
            "triangles",
            "square",
            "squares",
            "rectangle",
            "rectangles",
            "circle",
            "circles",
            "cube",
            "cubes",
            "sphere",
            "spheres",
            "cone",
            "cones",
            "cylinder",
            "cylinders",
        ),

        # ----------------------------------------------------
        # MATRICES
        # ----------------------------------------------------

        "matrix": (
            "inverse matrix",
            "matrix inverse",
            "matrix multiplication",
            "multiply matrices",
            "determinant of",
            "determinant",
            "matrices",
            "matrix",
        ),

        # ----------------------------------------------------
        # STATISTICS
        # ----------------------------------------------------

        "statistics": (
            "standard deviation",
            "variance of",
            "arithmetic mean",
            "mean of",
            "average of",
            "variance",
            "median",
            "mode",
            "mean",
            "average",
        ),

        # ----------------------------------------------------
        # PROBABILITY
        # ----------------------------------------------------

        "probability": (
            "probability of",
            "probability that",
            "chance of",
            "odds of",
            "probability",
            "chance",
            "odds",
        ),

        # ----------------------------------------------------
        # EXPLICIT ARITHMETIC REQUESTS
        # ----------------------------------------------------

        "arithmetic": (
            "calculate",
            "calculation",
            "compute",
            "evaluate",
            "evaluation",
            "work out",
        ),
    }

    # ========================================================
    # PURE ARITHMETIC PATTERN
    # ========================================================

    ARITHMETIC_PATTERN: re.Pattern[str] = re.compile(
        r"^[0-9\s\.\+\-\*/\^\(\)%=×÷−]+$"
    )

    # ========================================================
    # VARIABLE DETECTION
    #
    # Deliberately does NOT use:
    #
    #     \b[a-zA-Z]\b
    #
    # because:
    #
    #     2x + 5
    #
    # contains x directly beside 2.
    # ========================================================

    VARIABLE_PATTERN: re.Pattern[str] = re.compile(
        r"[a-zA-Z]"
    )

    # ========================================================
    # MATHEMATICAL OPERATOR DETECTION
    # ========================================================

    OPERATOR_PATTERN: re.Pattern[str] = re.compile(
        r"[\+\-\*/\^\(\)=×÷−]"
    )

    # ========================================================
    # WHITESPACE NORMALIZATION
    # ========================================================

    WHITESPACE_PATTERN: re.Pattern[str] = re.compile(
        r"\s+"
    )

    # ========================================================
    # POLITE PREFIXES
    # ========================================================

    POLITE_PREFIX_PATTERN: re.Pattern[str] = re.compile(
        r"^\s*(?:please|kindly|can you|could you|help me)\s+",
        flags=re.IGNORECASE,
    )

    # ========================================================
    # INITIALIZATION
    # ========================================================

    def __init__(self) -> None:
        """
        Initialize the mathematics detector.
        """

        self._compiled_rules: List[KeywordRule] = []

        self._compile_keyword_rules()

    # ========================================================
    # KEYWORD COMPILATION
    # ========================================================

    def _compile_keyword_rules(self) -> None:
        """
        Compile all mathematical keyword rules.

        Longer phrases are processed before shorter phrases.

        This prevents generic words from taking precedence over
        more specific expressions.
        """

        self._compiled_rules.clear()

        for intent, keywords in self.OPERATION_KEYWORDS.items():

            ordered_keywords = sorted(
                keywords,
                key=len,
                reverse=True,
            )

            for keyword in ordered_keywords:

                escaped_keyword = re.escape(
                    keyword
                )

                pattern = re.compile(
                    rf"(?<![A-Za-z])"
                    rf"{escaped_keyword}"
                    rf"(?![A-Za-z])",
                    flags=re.IGNORECASE,
                )

                self._compiled_rules.append(
                    KeywordRule(
                        pattern=pattern,
                        intent=intent,
                    )
                )

    # ========================================================
    # PUBLIC DETECTION API
    # ========================================================

    def detect(
        self,
        question: str,
    ) -> MathDetectionResult:
        """
        Detect mathematical intent from a user question.

        Returns:
            MathDetectionResult

        Example:

            detector.detect(
                "Solve 2x + 5 = 15"
            )

        Returns approximately:

            {
                "is_math": True,
                "intent": "solve",
                "expression": "2x + 5 = 15",
                "confidence": 0.98,
            }
        """

        # ----------------------------------------------------
        # Validate input
        # ----------------------------------------------------

        if not isinstance(
            question,
            str,
        ):
            return self._result(
                is_math=False,
                intent="general",
                expression="",
                confidence=0.0,
            )

        original = question.strip()

        if not original:

            return self._result(
                is_math=False,
                intent="general",
                expression="",
                confidence=0.0,
            )

        # ----------------------------------------------------
        # Remove polite conversational prefixes
        # ----------------------------------------------------

        normalized_question = (
            self.POLITE_PREFIX_PATTERN.sub(
                "",
                original,
            ).strip()
        )

        # ----------------------------------------------------
        # 1. Explicit mathematical intent
        # ----------------------------------------------------

        matched_intent = (
            self._detect_explicit_intent(
                normalized_question
            )
        )

        if matched_intent is not None:

            expression = (
                self._extract_expression(
                    normalized_question,
                    matched_intent,
                )
            )

            return self._result(
                is_math=True,
                intent=matched_intent,
                expression=expression,
                confidence=0.98,
            )

        # ----------------------------------------------------
        # 2. Pure arithmetic
        # ----------------------------------------------------

        if self.ARITHMETIC_PATTERN.fullmatch(
            normalized_question
        ):

            return self._result(
                is_math=True,
                intent="arithmetic",
                expression=normalized_question,
                confidence=1.0,
            )

        # ----------------------------------------------------
        # 3. Algebraic equation
        # ----------------------------------------------------

        if (
            "=" in normalized_question
            and self.VARIABLE_PATTERN.search(
                normalized_question
            )
        ):

            return self._result(
                is_math=True,
                intent="solve",
                expression=normalized_question,
                confidence=0.95,
            )

        # ----------------------------------------------------
        # 4. Symbolic algebraic expression
        # ----------------------------------------------------

        if (
            self.VARIABLE_PATTERN.search(
                normalized_question
            )
            and self.OPERATOR_PATTERN.search(
                normalized_question
            )
        ):

            return self._result(
                is_math=True,
                intent="simplify",
                expression=normalized_question,
                confidence=0.90,
            )

        # ----------------------------------------------------
        # 5. Not mathematics
        # ----------------------------------------------------

        return self._result(
            is_math=False,
            intent="general",
            expression=original,
            confidence=0.50,
        )

    # ========================================================
    # EXPLICIT INTENT DETECTION
    # ========================================================

    def _detect_explicit_intent(
        self,
        question: str,
    ) -> str | None:
        """
        Detect an explicitly stated mathematical operation.

        A deterministic priority order is used to prevent
        ambiguous keywords from being classified incorrectly.
        """

        lower_question = question.lower()

        priority_order = (
            "solve",
            "factor",
            "expand",
            "differentiate",
            "integrate",
            "geometry",
            "matrix",
            "statistics",
            "probability",
            "simplify",
            "arithmetic",
        )

        for intent in priority_order:

            keywords = self.OPERATION_KEYWORDS[
                intent
            ]

            ordered_keywords = sorted(
                keywords,
                key=len,
                reverse=True,
            )

            for keyword in ordered_keywords:

                if self._contains_keyword(
                    lower_question,
                    keyword.lower(),
                ):
                    return intent

        return None

    # ========================================================
    # SAFE KEYWORD MATCHING
    # ========================================================

    @staticmethod
    def _contains_keyword(
        question: str,
        keyword: str,
    ) -> bool:
        """
        Safely determine whether a keyword or phrase occurs.

        Prevents false partial matches.

        Example:

            "mean" should match:

                Find the mean of 5, 6, 7

            but should NOT match:

                meaning
        """

        pattern = re.compile(
            rf"(?<![A-Za-z])"
            rf"{re.escape(keyword)}"
            rf"(?![A-Za-z])",
            flags=re.IGNORECASE,
        )

        return (
            pattern.search(question)
            is not None
        )

    # ========================================================
    # EXPRESSION EXTRACTION
    # ========================================================

    def _extract_expression(
        self,
        question: str,
        intent: str,
    ) -> str:
        """
        Extract the useful mathematical expression/request.

        For symbolic mathematics, unnecessary instruction
        words are removed.

        For structured mathematics such as geometry,
        matrices, statistics, and probability, the complete
        request is preserved when necessary because the
        natural-language information may be required by the
        specialized solver.
        """

        cleaned = question.strip()

        cleaned = (
            self.POLITE_PREFIX_PATTERN.sub(
                "",
                cleaned,
            ).strip()
        )

        # ----------------------------------------------------
        # Solve
        # ----------------------------------------------------

        if intent == "solve":

            solve_patterns = (
                r"^solve\s+for\s+"
                r"[a-zA-Z]"
                r"\s*[:\-]?\s*(.+)$",

                r"^solve\s*[:\-]?\s*(.+)$",

                r"^find\s+the\s+value\s+of\s+"
                r"[a-zA-Z]"
                r"\s+in\s+(.+)$",

                r"^find\s+the\s+value\s+of\s+"
                r"[a-zA-Z]"
                r"\s*[:\-]\s*(.+)$",

                r"^find\s+"
                r"[a-zA-Z]"
                r"\s+in\s+(.+)$",

                r"^find\s+"
                r"[a-zA-Z]"
                r"\s*[:\-]\s*(.+)$",

                r"^determine\s+"
                r"[a-zA-Z]"
                r"\s+in\s+(.+)$",

                r"^determine\s+the\s+value\s+of\s+"
                r"[a-zA-Z]"
                r"\s+in\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    solve_patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Differentiate
        # ----------------------------------------------------

        if intent == "differentiate":

            patterns = (
                r"^differentiate\s+with\s+respect\s+to\s+"
                r"[a-zA-Z]"
                r"\s*[:\-]?\s*(.+)$",

                r"^differentiate\s+(.+)$",

                r"^find\s+the\s+derivative\s+of\s+(.+)$",

                r"^find\s+the\s+derivative\s+(.+)$",

                r"^derivative\s+of\s+(.+)$",

                r"^derivative\s*[:\-]\s*(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Integrate
        # ----------------------------------------------------

        if intent == "integrate":

            patterns = (
                r"^integrate\s+with\s+respect\s+to\s+"
                r"[a-zA-Z]"
                r"\s*[:\-]?\s*(.+)$",

                r"^integrate\s+(.+)$",

                r"^integral\s+of\s+(.+)$",

                r"^indefinite\s+integral\s+of\s+(.+)$",

                r"^definite\s+integral\s+of\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Factor
        # ----------------------------------------------------

        if intent == "factor":

            patterns = (
                r"^factorize\s+(.+)$",
                r"^factorise\s+(.+)$",
                r"^factor\s+out\s+(.+)$",
                r"^factor\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Expand
        # ----------------------------------------------------

        if intent == "expand":

            patterns = (
                r"^expand\s+the\s+brackets\s+(.+)$",
                r"^expand\s+the\s+expression\s+(.+)$",
                r"^expand\s+expression\s+(.+)$",
                r"^expand\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Simplify
        # ----------------------------------------------------

        if intent == "simplify":

            patterns = (
                r"^simplify\s+the\s+expression\s+(.+)$",
                r"^simplify\s+expression\s+(.+)$",
                r"^simplify\s+(.+)$",
                r"^reduce\s+to\s+lowest\s+terms\s+(.+)$",
                r"^reduce\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Arithmetic
        # ----------------------------------------------------

        if intent == "arithmetic":

            patterns = (
                r"^calculate\s+(.+)$",
                r"^calculation\s*[:\-]\s*(.+)$",
                r"^compute\s+(.+)$",
                r"^evaluate\s+(.+)$",
                r"^evaluation\s*[:\-]\s*(.+)$",
                r"^work\s+out\s+(.+)$",
            )

            expression = (
                self._extract_using_patterns(
                    cleaned,
                    patterns,
                )
            )

            if expression:
                return expression

        # ----------------------------------------------------
        # Geometry
        #
        # IMPORTANT:
        #
        # Do NOT aggressively strip geometry requests.
        #
        # Example:
        #
        #   Find the circumference of a circle with radius 7
        #
        # must remain available to the geometry solver.
        # ----------------------------------------------------

        if intent == "geometry":

            return self._clean_expression(
                cleaned
            )

        # ----------------------------------------------------
        # Matrix
        #
        # Preserve the complete matrix request because
        # natural-language information may identify the
        # required matrix operation.
        # ----------------------------------------------------

        if intent == "matrix":

            return self._clean_expression(
                cleaned
            )

        # ----------------------------------------------------
        # Statistics
        # ----------------------------------------------------

        if intent == "statistics":

            return self._clean_expression(
                cleaned
            )

        # ----------------------------------------------------
        # Probability
        # ----------------------------------------------------

        if intent == "probability":

            return self._clean_expression(
                cleaned
            )

        # ----------------------------------------------------
        # Defensive fallback
        # ----------------------------------------------------

        return self._clean_expression(
            cleaned
        )

    # ========================================================
    # PATTERN-BASED EXTRACTION
    # ========================================================

    @staticmethod
    def _extract_using_patterns(
        question: str,
        patterns: Tuple[str, ...],
    ) -> str:
        """
        Try a collection of extraction patterns.

        Returns an empty string if no pattern matches.
        """

        for pattern in patterns:

            match = re.match(
                pattern,
                question,
                flags=re.IGNORECASE,
            )

            if match:

                return MathDetector._clean_expression(
                    match.group(1)
                )

        return ""

    # ========================================================
    # EXPRESSION CLEANING
    # ========================================================

    @staticmethod
    def _clean_expression(
        expression: str,
    ) -> str:
        """
        Clean an extracted expression without changing its
        mathematical meaning.
        """

        cleaned = expression.strip()

        cleaned = cleaned.strip(
            " \t\n\r:,-"
        )

        cleaned = re.sub(
            r"\s+",
            " ",
            cleaned,
        )

        return cleaned

    # ========================================================
    # RESULT FACTORY
    # ========================================================

    @staticmethod
    def _result(
        is_math: bool,
        intent: str,
        expression: str,
        confidence: float,
    ) -> MathDetectionResult:
        """
        Create a standardized detection result.
        """

        return {
            "is_math": bool(is_math),
            "intent": str(intent),
            "expression": str(expression),
            "confidence": float(confidence),
        }


# ============================================================
# GLOBAL DETECTOR INSTANCE
# ============================================================

detector = MathDetector()


# ============================================================
# PUBLIC EXPORTS
# ============================================================

__all__ = [
    "MathDetectionResult",
    "KeywordRule",
    "MathDetector",
    "detector",
]