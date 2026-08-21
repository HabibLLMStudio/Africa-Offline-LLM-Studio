"""
============================================================
Africa Offline LLM Studio
Professional Expansion Solver
============================================================

Module:
    backend/math_engine/solvers/expand_solver.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Expand algebraic expressions deterministically using SymPy.

Responsibilities:
    1. Normalize mathematical input.
    2. Parse algebraic expressions.
    3. Expand products and powers.
    4. Return standardized solver responses.
    5. Provide LaTeX output.
    6. Preserve compatibility with the backend package structure.
============================================================
"""

from __future__ import annotations

from typing import Any

from sympy import expand, latex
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
# EXPAND SOLVER
# ============================================================

class ExpandSolver:
    """
    Deterministic algebraic expansion solver.
    """

    OPERATION = "expand"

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
        Expand an algebraic expression.

        Example:
            (x + 2)(x + 3)

        Returns:
            x**2 + 5*x + 6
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

            expanded = expand(parsed)

            result = str(expanded)

            return {
                "status": "success",
                "handled_by_sympy": True,
                "operation": self.OPERATION,
                "input_expression": input_expression,
                "normalized_expression": normalized_expression,
                "result": result,
                "answer": result,
                "solution": result,
                "latex": latex(expanded),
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
                    f"Could not expand expression: {exc}"
                ),
            }


# ============================================================
# SINGLETON INSTANCE
# ============================================================

expand_solver = ExpandSolver()


# ============================================================
# DIRECT TEST
# ============================================================

if __name__ == "__main__":

    tests = [
        "(x + 2)(x + 3)",
        "(x - 2)(x + 5)",
        "(2x + 3)(x - 4)",
        "(x + 1)^2",
        "(2x - 3)^2",
    ]

    print("=" * 70)
    print("AFRICA OFFLINE LLM STUDIO - EXPAND SOLVER TEST")
    print("=" * 70)

    for expression in tests:

        print()
        print("Input:", expression)

        result = expand_solver.solve(expression)

        print("Result:", result)

    print()
    print("=" * 70)
    print("EXPAND SOLVER TEST COMPLETED")
    print("=" * 70)