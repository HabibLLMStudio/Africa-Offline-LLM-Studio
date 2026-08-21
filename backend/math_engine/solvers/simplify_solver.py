"""
============================================================
Africa Offline LLM Studio
Professional Simplify Domain Solver
============================================================

Module:
    backend/math_engine/solvers/simplify_solver.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Deterministic simplification of arithmetic and algebraic
    expressions using SymPy.

Supported Features:
    - Basic arithmetic
    - Algebraic simplification
    - Implicit multiplication
    - Exponent notation using ^
    - Explicit multiplication
    - Parenthesized expressions
    - Symbolic expressions

Examples:
    3x + 5x - 2
        -> 8*x - 2

    2x^2 + 3x
        -> 2*x**2 + 3*x

    5(x + 1)
        -> 5*x + 5

    12 + 8
        -> 20

Design Principles:
    - Deterministic mathematical computation.
    - SymPy-backed symbolic computation.
    - Natural mathematical input.
    - Safe expression parsing.
    - Implicit multiplication support.
    - Standard ^ exponent notation support.
    - Standardized response structure.
    - Safe error handling.
    - No dependence on an external LLM for calculation.

Notes:
    This solver is intentionally deterministic.
    SymPy is responsible for parsing and simplifying
    mathematical expressions.
============================================================
"""

from __future__ import annotations

import logging
from typing import Any

import sympy as sp

from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


# ============================================================
# LOGGER
# ============================================================

logger = logging.getLogger(
    "LocalLLMStudio.SimplifySolver"
)


# ============================================================
# SYMPY PARSER TRANSFORMATIONS
# ============================================================

TRANSFORMATIONS = (
    standard_transformations
    + (
        implicit_multiplication_application,
        convert_xor,
    )
)


# ============================================================
# SIMPLIFY SOLVER
# ============================================================

class SimplifySolver:
    """
    Deterministic mathematical expression simplifier.

    The solver parses arithmetic and algebraic expressions
    using SymPy and simplifies them deterministically.

    Examples
    --------
    3x + 5x - 2
        -> 8*x - 2

    2x^2 + 3x
        -> 2*x**2 + 3*x

    5(x + 1)
        -> 5*x + 5

    12 + 8
        -> 20
    """

    # ========================================================
    # PUBLIC SOLVER
    # ========================================================

    def solve(
        self,
        expression: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """
        Parse and simplify a mathematical expression.

        Parameters
        ----------
        expression:
            Arithmetic or algebraic expression.

        **kwargs:
            Reserved for future solver options.

        Returns
        -------
        dict[str, Any]
            Standardized simplification response.
        """

        # ----------------------------------------------------
        # Validate input
        # ----------------------------------------------------

        if expression is None:
            return self._error(
                "No mathematical expression was provided."
            )

        expression = str(expression).strip()

        if not expression:
            return self._error(
                "Empty mathematical expression."
            )

        logger.info(
            "Simplify solver received: %s",
            expression,
        )

        try:
            # ------------------------------------------------
            # Normalize common mathematical symbols.
            # ------------------------------------------------

            cleaned_expr = self._normalize(
                expression
            )

            logger.debug(
                "Normalized simplify expression: %s",
                cleaned_expr,
            )

            # ------------------------------------------------
            # Parse using SymPy.
            #
            # Supported examples:
            #
            # 3x
            # 2x^2
            # 5(x + 1)
            #
            # The parser handles these safely without
            # manually modifying variable names.
            # ------------------------------------------------

            parsed_expr = parse_expr(
                cleaned_expr,
                transformations=TRANSFORMATIONS,
            )

            # ------------------------------------------------
            # Simplify deterministically.
            # ------------------------------------------------

            simplified_result = sp.simplify(
                parsed_expr
            )

            logger.info(
                "Simplification successful: %s -> %s",
                cleaned_expr,
                simplified_result,
            )

            # ------------------------------------------------
            # Build solution.
            # ------------------------------------------------

            solution = self._build_solution(
                cleaned_expr,
                parsed_expr,
                simplified_result,
            )

            # ------------------------------------------------
            # Standard response.
            # ------------------------------------------------

            return {
                "status": "success",
                "handled_by_sympy": True,
                "is_math": True,
                "intent": "simplification",
                "operation": "simplify",
                "expression": expression,
                "cleaned_expression": cleaned_expr,
                "parsed_expression": str(parsed_expr),
                "result": str(simplified_result),
                "raw_result": simplified_result,
                "answer": str(simplified_result),
                "solution": solution,
                "latex": sp.latex(
                    simplified_result
                ),
            }

        except (
            SyntaxError,
            TypeError,
            ValueError,
            sp.SympifyError,
        ) as exc:

            logger.error(
                "SimplifySolver parsing error: %s",
                exc,
            )

            return self._error(
                f"Could not simplify expression: {exc}",
                expression=expression,
            )

        except Exception as exc:

            logger.exception(
                "Unexpected SimplifySolver error: %s",
                exc,
            )

            return self._error(
                f"Simplification failed: {exc}",
                expression=expression,
            )

    # ========================================================
    # NORMALIZATION
    # ========================================================

    @staticmethod
    def _normalize(
        expression: str,
    ) -> str:
        """
        Normalize common Unicode mathematical symbols.

        Important
        ---------
        This method intentionally does NOT manually replace
        variable 'x' with '*x'.

        It also does NOT replace '*' with '**'.

        SymPy's parser transformations are responsible for
        implicit multiplication and exponent notation.
        """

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
            text = text.replace(
                old,
                new,
            )

        return text

    # ========================================================
    # SOLUTION BUILDER
    # ========================================================

    @staticmethod
    def _build_solution(
        cleaned_expression: str,
        parsed_expression: sp.Expr,
        simplified_result: sp.Expr,
    ) -> str:
        """
        Build a deterministic step-by-step solution.
        """

        return (
            "Step 1: Original expression\n"
            f"{cleaned_expression}\n\n"
            "Step 2: Parsed expression\n"
            f"{parsed_expression}\n\n"
            "Step 3: Simplify\n"
            f"{simplified_result}\n\n"
            "Final Answer\n"
            f"{simplified_result}"
        )

    # ========================================================
    # STANDARD ERROR RESPONSE
    # ========================================================

    @staticmethod
    def _error(
        message: str,
        expression: str = "",
    ) -> dict[str, Any]:
        """
        Build a standardized simplification error response.
        """

        return {
            "status": "error",
            "handled_by_sympy": False,
            "is_math": True,
            "intent": "simplification",
            "operation": "simplify",
            "expression": expression,
            "message": message,
        }


# ============================================================
# SINGLETON INSTANCE
# ============================================================

simplify_solver = SimplifySolver()


# ============================================================
# DIRECT MODULE TEST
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

    test_expressions = [
        "3x + 5x - 2",
        "2x^2 + 3x",
        "5(x + 1)",
        "10 + 5",
        "12 - 7",
        "4 * 6",
        "20 / 5",
        "x + x + x",
        "3a + 2a - a",
        "2(x + 3) + 4x",
    ]

    print()
    print("=" * 78)
    print(
        "AFRICA OFFLINE LLM STUDIO - "
        "SIMPLIFY SOLVER TEST"
    )
    print("=" * 78)

    for expression in test_expressions:

        print()
        print("-" * 78)
        print(
            f"Expression: {expression}"
        )
        print("-" * 78)

        result = simplify_solver.solve(
            expression
        )

        print(
            "Status:",
            result.get("status"),
        )

        print(
            "Expression:",
            result.get("expression"),
        )

        print(
            "Cleaned:",
            result.get(
                "cleaned_expression"
            ),
        )

        print(
            "Parsed:",
            result.get(
                "parsed_expression"
            ),
        )

        print(
            "Result:",
            result.get("result"),
        )

        print(
            "Answer:",
            result.get("answer"),
        )

        print(
            "LaTeX:",
            result.get("latex"),
        )

        print(
            "Message:",
            result.get("message"),
        )

    print()
    print("=" * 78)
    print(
        "SIMPLIFY SOLVER TEST COMPLETED"
    )
    print("=" * 78)