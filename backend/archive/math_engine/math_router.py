"""
=========================================================
Africa Offline LLM Studio
Math Router
Author: Habib Aliyu Yunus
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, Callable, Dict

from math_engine.intent_detector import detector
from math_engine.solvers.differentiation_solver import differentiation_solver
from math_engine.solvers.equation_solver import equation_solver
from math_engine.solvers.integration_solver import integration_solver
from math_engine.solvers.simplify_solver import simplify_solver

logger = logging.getLogger("MathRouter")


class MathRouter:
    """Detects mathematical intent and dispatches to the appropriate solver engine."""

    def __init__(self) -> None:
        self.dispatch_table: Dict[str, Callable[..., Any]] = {
            "simplify": simplify_solver.solve,
            "arithmetic": simplify_solver.solve,
            "solve": equation_solver.solve,
            "differentiate": differentiation_solver.solve,
            "integrate": integration_solver.solve,
        }

    def route_query(self, question: str, **kwargs: Any) -> Dict[str, Any]:
        """Detects intent and routes expression to the corresponding solver.

        Args:
            question: Raw input string containing the mathematical question.
            **kwargs: Extra parameters passed down to specific solvers (e.g., target_variable).

        Returns:
            Standardized payload output dictionary.
        """
        detection = detector.detect(question)

        if isinstance(detection, dict):
            intent = detection.get("intent", "general")
            expression = detection.get("expression", question)
            is_math = detection.get("is_math", False)
        else:
            intent = "general"
            expression = question
            is_math = False

        logger.info(
            "Detected Intent: %s | Expression: %s | Is Math: %s",
            intent,
            expression,
            is_math,
        )

        if not is_math:
            return {
                "status": "not_math",
                "handled_by_sympy": False,
                "is_math": False,
            }

        solver = self.dispatch_table.get(intent)

        if solver is None:
            logger.warning("No solver registered for intent '%s'. Falling back.", intent)
            return {
                "status": "unsupported_intent",
                "handled_by_sympy": False,
                "is_math": True,
            }

        try:
            # Dispatch expression along with optional solver kwargs
            result = solver(expression, **kwargs)

            # Standardize returned payload dict for chat_service.py orchestration
            if isinstance(result, dict):
                # Respect existing error status from individual solver
                if result.get("status") == "error":
                    result["handled_by_sympy"] = False
                else:
                    result["handled_by_sympy"] = True
                    result["status"] = result.get("status", "success")

                result["is_math"] = True

                if "solution" not in result and "answer" in result:
                    result["solution"] = result["answer"]

                return result

            # Standard payload format if solver returns a raw scalar value (str/int/float)
            return {
                "status": "success",
                "handled_by_sympy": True,
                "is_math": True,
                "answer": str(result),
                "solution": str(result),
                "result": str(result),
                "raw_result": result,
            }

        except Exception as exc:
            logger.exception(
                "Math solver execution failed for expression '%s': %s",
                expression,
                exc,
            )

            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": True,
                "message": str(exc),
            }


math_router = MathRouter()


def process_math_query(question: str, **kwargs: Any) -> Dict[str, Any]:
    """Module entry point for chat_service.py.

    Accepts **kwargs to remain completely backward-compatible.
    """
    return math_router.route_query(question, **kwargs)