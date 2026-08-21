"""
============================================================
Africa Offline LLM Studio
Professional Mathematical Router
============================================================

Module:
    backend/math_engine/math_router.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Central routing layer for the deterministic mathematics engine.

Responsibilities:
    1. Detect mathematical intent from natural-language questions.
    2. Extract the mathematical expression through the intent detector.
    3. Route explicit intents to the appropriate deterministic solver.
    4. Support specialized mathematical domains.
    5. Preserve detailed solver responses.
    6. Provide standardized router metadata.
    7. Provide safe handling when a solver is unavailable.
    8. Preserve compatibility with existing ChatService imports.
    9. Keep deterministic mathematics separate from the general LLM layer.

Public API:
    math_router.route(intent, expression)
    math_router.route_query(question)
    math_router.process(question)
    process_math_query(question)

Important:
    route() is the explicit/internal API.

        math_router.route("differentiate", "x^2")

    route_query() is the natural-language/user API.

        math_router.route_query("differentiate x^2")

    Do NOT call:

        math_router.route("differentiate x^2")

    because route() intentionally requires two arguments:
        intent
        expression
============================================================
"""

from __future__ import annotations

import logging
import time
from typing import Any, Callable, Dict, Optional


# ============================================================
# LOGGER
# ============================================================

logger = logging.getLogger("AfricaOfflineLLM.MathRouter")


# ============================================================
# TYPE ALIASES
# ============================================================

SolverHandler = Callable[..., Any]


# ============================================================
# SOLVER IMPORTS
# ============================================================

# ------------------------------------------------------------
# Equation Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.equation_solver import (
        equation_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.equation_solver import (
            equation_solver,
        )
    except ImportError:
        equation_solver = None


# ------------------------------------------------------------
# Simplification Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.simplify_solver import (
        simplify_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.simplify_solver import (
            simplify_solver,
        )
    except ImportError:
        simplify_solver = None


# ------------------------------------------------------------
# Arithmetic Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.arithmetic_solver import (
        arithmetic_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.arithmetic_solver import (
            arithmetic_solver,
        )
    except ImportError:
        arithmetic_solver = None


# ------------------------------------------------------------
# Factorization Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.factor_solver import (
        factor_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.factor_solver import (
            factor_solver,
        )
    except ImportError:
        factor_solver = None


# ------------------------------------------------------------
# Expansion Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.expand_solver import (
        expand_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.expand_solver import (
            expand_solver,
        )
    except ImportError:
        expand_solver = None


# ------------------------------------------------------------
# Differentiation Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.differentiation_solver import (
        differentiation_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.differentiation_solver import (
            differentiation_solver,
        )
    except ImportError:
        differentiation_solver = None


# ------------------------------------------------------------
# Integration Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.integration_solver import (
        integration_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.integration_solver import (
            integration_solver,
        )
    except ImportError:
        integration_solver = None


# ------------------------------------------------------------
# Geometry Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.geometry_solver import (
        geometry_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.geometry_solver import (
            geometry_solver,
        )
    except ImportError:
        geometry_solver = None


# ------------------------------------------------------------
# Calculus Solver
# ------------------------------------------------------------

try:
    from backend.math_engine.solvers.calculus_solver import (
        calculus_solver,
    )
except ImportError:
    try:
        from math_engine.solvers.calculus_solver import (
            calculus_solver,
        )
    except ImportError:
        calculus_solver = None


# ============================================================
# INTENT DETECTOR
# ============================================================

try:
    from backend.math_engine.detector import detector
except ImportError:
    try:
        from math_engine.detector import detector
    except ImportError:
        detector = None


# ============================================================
# SUPPORTED DETERMINISTIC INTENTS
# ============================================================

MATH_INTENTS = {
    "arithmetic",
    "simplify",
    "solve",
    "factor",
    "factorize",
    "expand",
    "differentiate",
    "integrate",
    "geometry",
    "calculus",
}


# ============================================================
# MATH ROUTER
# ============================================================

class MathRouter:
    """
    Central deterministic mathematics routing engine.

    The router does not perform mathematical calculations itself.

    It:
        1. receives an intent and expression,
        2. selects the appropriate solver,
        3. executes the solver,
        4. preserves the solver's response,
        5. adds standardized router metadata.

    Public routing modes:

        route(intent, expression)
            Explicit/internal routing.

        route_query(question)
            Natural-language/user routing.
    """

    ENGINE_NAME = "Africa Offline Mathematics Engine"
    ENGINE_VERSION = "2.0.0"
    POWERED_BY = "SymPy CAS"

    def __init__(self) -> None:
        """
        Initialize the router and construct the solver dispatch table.
        """

        self._dispatch_map: Dict[
            str,
            Optional[SolverHandler],
        ] = {}

        self.refresh_dispatch_table()

    # ========================================================
    # DISPATCH TABLE
    # ========================================================

    def refresh_dispatch_table(self) -> None:
        """
        Build the deterministic solver dispatch table.

        A solver is registered only if its import succeeded.
        This allows optional solver modules to be unavailable
        without preventing the entire router from loading.
        """

        self._dispatch_map = {
            # Arithmetic
            "arithmetic": (
                arithmetic_solver.solve
                if arithmetic_solver is not None
                else None
            ),

            # Simplification
            "simplify": (
                simplify_solver.solve
                if simplify_solver is not None
                else None
            ),

            # Equation solving
            "solve": (
                equation_solver.solve
                if equation_solver is not None
                else None
            ),

            # Factorization
            "factor": (
                factor_solver.solve
                if factor_solver is not None
                else None
            ),

            "factorize": (
                factor_solver.solve
                if factor_solver is not None
                else None
            ),

            # Expansion
            "expand": (
                expand_solver.solve
                if expand_solver is not None
                else None
            ),

            # Differentiation
            "differentiate": (
                differentiation_solver.solve
                if differentiation_solver is not None
                else None
            ),

            # Integration
            "integrate": (
                integration_solver.solve
                if integration_solver is not None
                else None
            ),

            # Geometry
            "geometry": (
                geometry_solver.solve
                if geometry_solver is not None
                else None
            ),

            # General calculus solver
            "calculus": (
                calculus_solver.solve
                if calculus_solver is not None
                else None
            ),
        }

    # ========================================================
    # BACKWARD COMPATIBILITY
    # ========================================================

    def process(
        self,
        question: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Backward-compatible entry point used by existing services.

        Example:

            math_router.process("differentiate x^2")
        """

        return self.route_query(
            question,
            **kwargs,
        )

    # ========================================================
    # NATURAL-LANGUAGE ROUTING
    # ========================================================

    def route_query(
        self,
        question: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Detect intent from a natural-language mathematical question
        and route the extracted expression to the correct solver.

        Example:

            math_router.route_query(
                "find the derivative of sin(x^2)"
            )

        The detector is responsible for identifying the intent and
        expression. The router then performs explicit dispatch.
        """

        start_time = time.perf_counter()

        if not isinstance(question, str):
            return self._error_response(
                question=str(question),
                error="Question must be a string.",
            )

        question = question.strip()

        if not question:
            return self._error_response(
                question=question,
                error="Question cannot be empty.",
            )

        if detector is None:
            return self._error_response(
                question=question,
                error=(
                    "Mathematical intent detector is unavailable. "
                    "Expected backend.math_engine.detector."
                ),
            )

        try:
            detected = detector.detect(question)

            intent, expression = self._extract_detection(
                detected,
                question,
            )

            result = self.route(
                intent,
                expression,
                **kwargs,
            )

            execution_time_ms = round(
                (time.perf_counter() - start_time) * 1000,
                3,
            )

            result["original_question"] = question
            result["detected_intent"] = intent
            result["detected_expression"] = expression
            result["execution_time_ms"] = execution_time_ms

            return result

        except Exception as exc:
            logger.exception(
                "MathRouter route_query() failed for question=%r",
                question,
            )

            return self._error_response(
                question=question,
                error=str(exc),
                execution_time_ms=round(
                    (time.perf_counter() - start_time) * 1000,
                    3,
                ),
            )

    # ========================================================
    # EXPLICIT ROUTING
    # ========================================================

    def route(
        self,
        intent: str,
        expression: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Explicitly route an intent and mathematical expression.

        This is the internal/deterministic API.

        Correct:

            math_router.route(
                "differentiate",
                "x^2",
            )

        Incorrect:

            math_router.route(
                "differentiate x^2",
            )

        Parameters:
            intent:
                Mathematical operation/intent.

            expression:
                Mathematical expression to process.

        Returns:
            Standardized solver response.
        """

        normalized_intent = self._normalize_intent(intent)
        normalized_expression = (
            expression.strip()
            if isinstance(expression, str)
            else str(expression)
        )

        if not normalized_intent:
            return self._error_response(
                question=normalized_expression,
                error="Mathematical intent cannot be empty.",
            )

        if not normalized_expression:
            return self._error_response(
                question=normalized_expression,
                error="Mathematical expression cannot be empty.",
            )

        logger.info(
            "Routing mathematical expression: intent=%s expression=%r",
            normalized_intent,
            normalized_expression,
        )

        # ----------------------------------------------------
        # Unsupported intent
        # ----------------------------------------------------

        if normalized_intent not in MATH_INTENTS:
            return self._llm_fallback_response(
                intent=normalized_intent,
                expression=normalized_expression,
            )

        # ----------------------------------------------------
        # Find solver
        # ----------------------------------------------------

        solver = self._dispatch_map.get(
            normalized_intent,
        )

        if solver is None:
            return self._solver_unavailable_response(
                intent=normalized_intent,
                expression=normalized_expression,
            )

        # ----------------------------------------------------
        # Execute solver
        # ----------------------------------------------------

        try:
            solver_response = solver(
                normalized_expression,
                **kwargs,
            )

        except TypeError:
            # Some existing solver APIs may not accept optional
            # keyword arguments. Retry without kwargs.
            try:
                solver_response = solver(
                    normalized_expression,
                )
            except Exception as exc:
                logger.exception(
                    "Solver execution failed: intent=%s expression=%r",
                    normalized_intent,
                    normalized_expression,
                )

                return self._error_response(
                    question=normalized_expression,
                    intent=normalized_intent,
                    error=str(exc),
                )

        except Exception as exc:
            logger.exception(
                "Solver execution failed: intent=%s expression=%r",
                normalized_intent,
                normalized_expression,
            )

            return self._error_response(
                question=normalized_expression,
                intent=normalized_intent,
                error=str(exc),
            )

        # ----------------------------------------------------
        # Standardize solver response
        # ----------------------------------------------------

        return self._standardize_solver_response(
            solver_response=solver_response,
            intent=normalized_intent,
            expression=normalized_expression,
        )

    # ========================================================
    # DETECTOR RESULT EXTRACTION
    # ========================================================

    def _extract_detection(
        self,
        detected: Any,
        original_question: str,
    ) -> tuple[str, str]:
        """
        Extract intent and expression from the detector result.

        The detector may return:
            - a dictionary,
            - an object with attributes,
            - a plain string.

        The preferred structure is:

            {
                "intent": "...",
                "expression": "..."
            }
        """

        intent = "general"
        expression = original_question

        # ----------------------------------------------------
        # Dictionary result
        # ----------------------------------------------------

        if isinstance(detected, dict):
            intent = (
                detected.get("intent")
                or detected.get("category")
                or detected.get("operation")
                or "general"
            )

            expression = (
                detected.get("expression")
                or detected.get("normalized_expression")
                or detected.get("query")
                or original_question
            )

        # ----------------------------------------------------
        # Object result
        # ----------------------------------------------------

        elif hasattr(detected, "intent") or hasattr(
            detected,
            "category",
        ):
            intent = (
                getattr(detected, "intent", None)
                or getattr(detected, "category", None)
                or getattr(detected, "operation", None)
                or "general"
            )

            expression = (
                getattr(detected, "expression", None)
                or getattr(
                    detected,
                    "normalized_expression",
                    None,
                )
                or original_question
            )

        # ----------------------------------------------------
        # String result
        # ----------------------------------------------------

        elif isinstance(detected, str):
            intent = detected

        return (
            self._normalize_intent(intent),
            str(expression).strip(),
        )

    # ========================================================
    # INTENT NORMALIZATION
    # ========================================================

    @staticmethod
    def _normalize_intent(
        intent: Any,
    ) -> str:
        """
        Normalize intent names into canonical router names.
        """

        if intent is None:
            return "general"

        normalized = str(intent).strip().lower()

        aliases = {
            "calculate": "arithmetic",
            "calculation": "arithmetic",
            "evaluate": "arithmetic",
            "evaluation": "arithmetic",

            "factorization": "factor",
            "factorise": "factor",
            "factorise_expression": "factor",
            "factorize_expression": "factor",

            "differentiate_function": "differentiate",
            "derivative": "differentiate",
            "differentiate_function": "differentiate",

            "integration": "integrate",
            "integral": "integrate",

            "expansion": "expand",
            "expand_expression": "expand",

            "simplification": "simplify",
            "simplify_expression": "simplify",

            "equation": "solve",
            "equation_solving": "solve",

            "geometry_problem": "geometry",
        }

        return aliases.get(
            normalized,
            normalized,
        )

    # ========================================================
    # STANDARD RESPONSE
    # ========================================================

    def _standardize_solver_response(
        self,
        solver_response: Any,
        intent: str,
        expression: str,
    ) -> Dict[str, Any]:
        """
        Preserve the solver's complete response while adding
        router-level metadata.

        This intentionally does not replace the solver's detailed
        'solution' field with only the raw result.
        """

        if not isinstance(solver_response, dict):
            solver_response = {
                "status": "success",
                "result": str(solver_response),
                "answer": str(solver_response),
            }

        result = dict(solver_response)

        status = result.get(
            "status",
            "success",
        )

        result.setdefault(
            "status",
            status,
        )

        result.setdefault(
            "intent",
            intent,
        )

        result.setdefault(
            "operation",
            intent,
        )

        result.setdefault(
            "expression",
            expression,
        )

        result.setdefault(
            "answer",
            result.get("result"),
        )

        result.setdefault(
            "result",
            result.get("answer"),
        )

        result.setdefault(
            "solution",
            result.get("answer"),
        )

        result.setdefault(
            "is_math",
            True,
        )

        result.setdefault(
            "handled_by_sympy",
            True,
        )

        result.setdefault(
            "engine",
            self.ENGINE_NAME,
        )

        result.setdefault(
            "engine_version",
            self.ENGINE_VERSION,
        )

        result.setdefault(
            "powered_by",
            self.POWERED_BY,
        )

        return result

    # ========================================================
    # SOLVER UNAVAILABLE
    # ========================================================

    def _solver_unavailable_response(
        self,
        intent: str,
        expression: str,
    ) -> Dict[str, Any]:
        """
        Return a controlled error when a required solver is
        unavailable.
        """

        message = (
            f"The '{intent}' mathematical solver is unavailable. "
            f"Expected a compatible solver module in "
            f"backend.math_engine.solvers."
        )

        logger.error(
            "%s Expression=%r",
            message,
            expression,
        )

        return {
            "status": "error",
            "handled_by_sympy": False,
            "is_math": True,
            "intent": intent,
            "operation": intent,
            "expression": expression,
            "answer": None,
            "result": None,
            "solution": None,
            "error": message,
            "engine": self.ENGINE_NAME,
            "engine_version": self.ENGINE_VERSION,
            "powered_by": self.POWERED_BY,
        }

    # ========================================================
    # GENERAL / LLM FALLBACK
    # ========================================================

    def _llm_fallback_response(
        self,
        intent: str,
        expression: str,
    ) -> Dict[str, Any]:
        """
        Return a controlled response for non-deterministic or
        unsupported mathematical intents.

        The general LLM layer can use this response to decide
        whether the question should be handled outside the
        deterministic mathematics engine.
        """

        logger.info(
            "Intent '%s' is not handled by the deterministic "
            "mathematics router.",
            intent,
        )

        return {
            "status": "fallback",
            "handled_by_sympy": False,
            "is_math": False,
            "intent": intent,
            "operation": intent,
            "expression": expression,
            "answer": None,
            "result": None,
            "solution": None,
            "message": (
                "This request is not handled by the deterministic "
                "mathematics solver."
            ),
            "engine": self.ENGINE_NAME,
            "engine_version": self.ENGINE_VERSION,
            "powered_by": self.POWERED_BY,
        }

    # ========================================================
    # ERROR RESPONSE
    # ========================================================

    def _error_response(
        self,
        question: str,
        error: str,
        intent: Optional[str] = None,
        execution_time_ms: Optional[float] = None,
    ) -> Dict[str, Any]:
        """
        Build a consistent router error response.
        """

        response: Dict[str, Any] = {
            "status": "error",
            "handled_by_sympy": False,
            "is_math": True,
            "intent": intent,
            "expression": question,
            "answer": None,
            "result": None,
            "solution": None,
            "error": error,
            "engine": self.ENGINE_NAME,
            "engine_version": self.ENGINE_VERSION,
            "powered_by": self.POWERED_BY,
        }

        if execution_time_ms is not None:
            response["execution_time_ms"] = execution_time_ms

        return response


# ============================================================
# SINGLETON ROUTER INSTANCE
# ============================================================

math_router = MathRouter()


# ============================================================
# MODULE-LEVEL COMPATIBILITY FUNCTIONS
# ============================================================

def process_math_query(
    question: str,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Process a natural-language mathematical question.

    Compatibility API used by existing backend services.

    Example:

        process_math_query("differentiate x^2")
    """

    return math_router.route_query(
        question,
        **kwargs,
    )


def route_query(
    question: str,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Module-level convenience wrapper for natural-language routing.

    Example:

        route_query("integrate x^2")
    """

    return math_router.route_query(
        question,
        **kwargs,
    )


# ============================================================
# LOCAL DIAGNOSTICS
# ============================================================

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(name)s - "
            "%(levelname)s - "
            "%(message)s"
        ),
    )

    print()
    print("=" * 80)
    print("AFRICA OFFLINE LLM STUDIO")
    print("MATHEMATICAL ROUTER DIAGNOSTICS")
    print("=" * 80)

    # --------------------------------------------------------
    # Explicit route() tests
    # --------------------------------------------------------

    explicit_tests = [
        ("arithmetic", "2 + 5"),
        ("simplify", "3x + 5x - 2"),
        ("solve", "2x + 5 = 15"),
        ("factor", "x^2 - 9"),
        ("expand", "(x + 2)(x + 3)"),
        ("differentiate", "x^2"),
        ("differentiate", "sin(x^2)"),
        ("integrate", "x^2"),
        ("geometry", "area of a circle with radius 7"),
    ]

    print()
    print("-" * 80)
    print("EXPLICIT ROUTING TESTS")
    print("-" * 80)

    for intent, expression in explicit_tests:
        print()
        print(f"Intent     : {intent}")
        print(f"Expression : {expression}")

        result = math_router.route(
            intent,
            expression,
        )

        print(f"Status     : {result.get('status')}")
        print(f"Answer     : {result.get('answer')}")
        print(f"Result     : {result.get('result')}")

    # --------------------------------------------------------
    # Natural-language route_query() tests
    # --------------------------------------------------------

    natural_language_tests = [
        "differentiate x^2",
        "find the derivative of sin(x^2)",
        "find the derivative of 5x^4 - 3x + 7",
        "integrate x^2",
        "find the integral of cos(x)",
        "factorize x^2 - 9",
        "factor x^2 + 5x + 6",
        "expand (x + 2)(x + 3)",
        "simplify 3x + 5x - 2",
        "solve 2x + 5 = 15",
    ]

    print()
    print("-" * 80)
    print("NATURAL-LANGUAGE ROUTING TESTS")
    print("-" * 80)

    for question in natural_language_tests:
        print()
        print(f"Question : {question}")

        result = math_router.route_query(
            question,
        )

        print(f"Status   : {result.get('status')}")
        print(f"Intent   : {result.get('intent')}")
        print(
            f"Expression: "
            f"{result.get('expression')}"
        )
        print(f"Answer   : {result.get('answer')}")
        print(
            f"Time     : "
            f"{result.get('execution_time_ms')} ms"
        )

    print()
    print("=" * 80)
    print("MATHEMATICAL ROUTER DIAGNOSTICS COMPLETED")
    print("=" * 80)