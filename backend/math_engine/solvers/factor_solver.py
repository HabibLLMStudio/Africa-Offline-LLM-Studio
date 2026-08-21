"""
============================================================
Africa Offline LLM Studio
Professional Factorization Solver
============================================================

Module:
    backend/math_engine/solvers/factor_solver.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Factor algebraic expressions deterministically using SymPy.

Responsibilities:
    1. Normalize mathematical input.
    2. Parse mathematical expressions safely.
    3. Factor algebraic expressions.
    4. Return standardized solver responses.
    5. Provide LaTeX output for presentation.
    6. Preserve compatibility with the backend package structure.

Design Principle:
    Mathematical computation belongs inside the specialized
    solver rather than inside the mathematical router.
============================================================
"""

from __future__ import annotations

from typing import Any

from sympy import factor, latex
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


# ============================================================
# SYMPY TRANSFORMATIONS
# ============================================================

TRANSFORMATIONS = (
    standard_transformations
    + (
        convert_xor,
        implicit_multiplication_application,
    )
)


# ============================================================
# FACTOR SOLVER
# ============================================================

class FactorSolver:
    """
    Deterministic algebraic factorization solver.
    """

    OPERATION = "factor"

    # --------------------------------------------------------
    # INPUT NORMALIZATION
    # --------------------------------------------------------

    @staticmethod
    def normalize_expression(expression: str) -> str:
        """
        Normalize common mathematical notation.
        """

        expression = str(expression).strip()

        replacements = {
            "×": "*",
            "÷": "/",
            "−": "-",
            "–": "-",
            "—": "-",
        }

        for old, new in replacements.items():
            expression = expression.replace(old, new)

        return expression

    # --------------------------------------------------------
    # SOLVE
    # --------------------------------------------------------

    def solve(
        self,
        expression: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """
        Factor an algebraic expression.

        Example:
            x^2 - 9

        Returns:
            (x - 3)*(x + 3)
        """

        if expression is None:
            return {
                "status": "error",
                "handled_by_sympy": False,
                "operation": self.OPERATION,
                "message": "No expression was provided.",
            }

        input_expression = str(expression).strip()

        if not input_expression:
            return {
                "status": "error",
                "handled_by_sympy": False,
                "operation": self.OPERATION,
                "message": "Empty expression received.",
            }

        normalized_expression = self.normalize_expression(
            input_expression
        )

        try:
            parsed = parse_expr(
                normalized_expression,
                transformations=TRANSFORMATIONS,
            )

            factored = factor(parsed)

            result = str(factored)

            return {
                "status": "success",
                "handled_by_sympy": True,
                "operation": self.OPERATION,
                "input_expression": input_expression,
                "normalized_expression": normalized_expression,
                "result": result,
                "answer": result,
                "solution": result,
                "latex": latex(factored),
                "message": None,
            }

        except Exception as exc:

            return {
                "status": "error",
                "handled_by_sympy": False,
                "operation": self.OPERATION,
                "input_expression": input_expression,
                "normalized_expression": normalized_expression,
                "result": None,
                "answer": None,
                "solution": None,
                "latex": None,
                "message": (
                    f"Could not factor expression: {exc}"
                ),
            }


# ============================================================
# SINGLETON INSTANCE
# ============================================================

factor_solver = FactorSolver()


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    tests = [
        "x^2 - 9",
        "x^2 + 5x + 6",
        "x^2 - 5x + 6",
        "x^2 - 16",
        "2x^2 + 6x",
    ]

    print("=" * 70)
    print("AFRICA OFFLINE LLM STUDIO - FACTOR SOLVER TEST")
    print("=" * 70)

    for expression in tests:

        print()
        print("Input:", expression)

        result = factor_solver.solve(expression)

        print("Result:", result)

    print()
    print("=" * 70)
    print("FACTOR SOLVER TEST COMPLETED")
    print("=" * 70)