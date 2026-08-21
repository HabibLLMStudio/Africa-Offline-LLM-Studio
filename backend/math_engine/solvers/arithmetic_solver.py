"""
=========================================================
Africa Offline LLM Studio
Arithmetic Solver

Author:
    Habib Aliyu Yunus
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any

import sympy as sp
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

logger = logging.getLogger("LocalLLMStudio.ArithmeticSolver")

TRANSFORMATIONS = (
    standard_transformations
    + (implicit_multiplication_application,)
)


class ArithmeticSolver:
    """Deterministic arithmetic evaluation engine."""

    def solve(self, expression: str) -> dict[str, Any]:
        """Evaluate an arithmetic expression exactly."""

        try:
            if expression is None:
                return self._error(
                    "Arithmetic expression cannot be None."
                )

            expression = str(expression).strip()

            if not expression:
                return self._error(
                    "Arithmetic expression cannot be empty."
                )

            # Normalize common Unicode operators.
            normalized = self._normalize(expression)

            # Parse using SymPy.
            parsed = parse_expr(
                normalized,
                transformations=TRANSFORMATIONS,
            )

            # Evaluate exactly.
            result = sp.simplify(parsed)

            return {
                "status": "success",
                "handled_by_sympy": True,
                "is_math": True,
                "intent": "arithmetic",
                "operation": "calculate",
                "expression": expression,
                "normalized_expression": normalized,
                "parsed_expression": str(parsed),
                "result": str(result),
                "raw_result": result,
                "answer": str(result),
                "solution": (
                    "Step 1: Original expression\n"
                    f"{expression}\n\n"
                    "Step 2: Evaluate\n"
                    f"{result}\n\n"
                    "Final Answer\n"
                    f"{result}"
                ),
                "latex": sp.latex(result),
                "message": None,
            }

        except (
            SyntaxError,
            TypeError,
            ValueError,
            sp.SympifyError,
        ) as exc:

            logger.error(
                "ArithmeticSolver parsing error: %s",
                exc,
            )

            return self._error(
                f"Could not calculate expression: {exc}",
                expression,
            )

        except Exception as exc:

            logger.exception(
                "Unexpected ArithmeticSolver error."
            )

            return self._error(
                f"Arithmetic calculation failed: {exc}",
                expression,
            )

    @staticmethod
    def _normalize(expression: str) -> str:
        """Normalize common mathematical symbols."""

        text = expression.strip()

        replacements = {
            "×": "*",
            "·": "*",
            "−": "-",
            "–": "-",
            "—": "-",
            "÷": "/",
            "π": "pi",
        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def _error(
        message: str,
        expression: str = "",
    ) -> dict[str, Any]:

        return {
            "status": "error",
            "handled_by_sympy": False,
            "is_math": True,
            "intent": "arithmetic",
            "operation": "calculate",
            "expression": expression,
            "message": message,
        }


arithmetic_solver = ArithmeticSolver()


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

    tests = [
        "2 + 5",
        "12 - 7",
        "4 * 6",
        "20 / 5",
        "2 + 3 * 4",
        "10 / 2 + 6",
    ]

    print("=" * 70)
    print("ARITHMETIC SOLVER TEST")
    print("=" * 70)

    for expression in tests:

        print()
        print("Expression:", expression)

        result = arithmetic_solver.solve(expression)

        print("Status:", result["status"])
        print("Answer:", result.get("answer"))
        print("LaTeX:", result.get("latex"))

    print()
    print("ARITHMETIC SOLVER TEST COMPLETED")