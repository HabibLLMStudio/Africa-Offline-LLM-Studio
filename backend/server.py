"""
=========================================================
Africa Offline LLM Studio
Module: Simplify & Algebraic Solver Engine
Path: backend/math_engine/simplify_solver.py

Author: Habib Aliyu Yunus
Description: Handles non-equation algebraic expressions, arithmetic,
              expansion, factorization, and symbolic simplification
              using SymPy CAS with implicit multiplication parsing.
=========================================================
"""

from __future__ import annotations

import logging
import re
from typing import Any, Dict, Optional, Tuple, TypedDict

from sympy import (
    Expr,
    Symbol,
    expand,
    factor,
    latex,
    simplify,
    sympify,
)
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

logger = logging.getLogger("SimplifySolver")

# Transformations allowing implicit operations like '2x' -> '2*x' and '3(a+b)' -> '3*(a+b)'
TRANSFORMATIONS = (
    standard_transformations + (implicit_multiplication_application,)
)


class SolverSuccessResponse(TypedDict):
    status: str
    handled_by_sympy: bool
    problem: str
    operation: str
    expression: str
    answer: str
    result: str
    latex: str


class SolverErrorResponse(TypedDict):
    status: str
    handled_by_sympy: bool
    message: str


class SimplifySolver:
    """Professional algebraic simplification engine.

    Supports:
    • Arithmetic (e.g., 1+1, 20/4)
    • Algebra & Term Combination (e.g., 2x+3x, 4x+7y-2x+3y)
    • Expansion (e.g., expand (x+2)^2)
    • Factorization (e.g., factor x^2+5x+6)
    • Symbolic Simplification (e.g., sin(x)^2 + cos(x)^2)
    """

    def solve(self, expression: str) -> Dict[str, Any]:
        """Public API method to process non-equation mathematical expressions.

        Detects operation intent, parses expression, and returns standardized output.
        """
        if not expression or not expression.strip():
            return self._error_response("Empty or invalid mathematical expression.")

        raw_problem = expression.strip()

        try:
            # Step 1: Detect Operation and Extract Clean Expression Text
            operation, clean_text = self._detect_operation(raw_problem)

            # Step 2: Parse Expression into SymPy Object
            parsed_expr = self._parse_expression(clean_text)
            if parsed_expr is None:
                return self._error_response("Invalid mathematical expression syntax.")

            # Step 3: Execute Target Mathematical Operation
            raw_solution = self._execute_operation(parsed_expr, operation)

            # Step 4: Format Results for Standard Output & UI Display
            answer_str = str(raw_solution)
            display_result = self._format_display(raw_solution)
            latex_result = self._format_latex(raw_solution)

            return {
                "status": "success",
                "handled_by_sympy": True,
                "problem": raw_problem,
                "operation": operation,
                "expression": str(parsed_expr),
                "answer": answer_str,
                "result": display_result,
                "latex": latex_result,
            }

        except Exception as err:
            logger.error(
                f"SimplifySolver evaluation error for '{expression}': {err}",
                exc_info=True,
            )
            return self._error_response(f"Unable to process expression: {str(err)}")

    # ---------------------------------------------------------
    # Internal Pipeline Methods
    # ---------------------------------------------------------

    def _detect_operation(self, text: str) -> Tuple[str, str]:
        """Automatically detects keywords ('expand', 'factor', 'simplify') and

        extracts the clean mathematical expression.
        """
        lower_text = text.lower().strip()

        # Check for explicit prefix commands
        if lower_text.startswith("expand"):
            clean = re.sub(r"^expand\s*", "", text, flags=re.IGNORECASE)
            return "expand", clean.strip()

        if lower_text.startswith("factor"):
            clean = re.sub(r"^factor\s*", "", text, flags=re.IGNORECASE)
            return "factor", clean.strip()

        if lower_text.startswith("simplify"):
            clean = re.sub(r"^simplify\s*", "", text, flags=re.IGNORECASE)
            return "simplify", clean.strip()

        # Default behavior: automatically apply symbolic simplification
        return "simplify", text

    def _parse_expression(self, text: str) -> Optional[Expr]:
        """Parses text string into a SymPy expression object.

        Normalizes characters like '^' -> '**' and handles implicit
        multiplication (e.g., '2x').
        """
        try:
            # Pre-clean string for common math symbols
            normalized = text.replace("^", "**").replace("×", "*").replace("÷", "/")

            # Remove natural language fluff words if present
            normalized = re.sub(
                r"(?i)\b(what is|calculate|evaluate|solve)\b", "", normalized
            ).strip(" ?=")

            # Parse expression with implicit multiplication support
            parsed = parse_expr(normalized, transformations=TRANSFORMATIONS)
            return parsed
        except Exception as e:
            logger.debug(f"Parsing failed for '{text}': {e}")
            return None

    def _execute_operation(self, expr: Expr, operation: str) -> Expr:
        """Executes the requested CAS operation on the parsed SymPy

        expression.
        """
        if operation == "expand":
            return expand(expr)

        if operation == "factor":
            return factor(expr)

        # Default "simplify" / evaluate
        evaluated = simplify(expr)
        if (
            evaluated.is_number
            and not evaluated.is_Integer
            and hasattr(evaluated, "evalf")
        ):
            # If expression yields exact number like float, format cleanly
            return evaluated.evalf()

        return evaluated

    def _format_display(self, result_expr: Expr) -> str:
        """Converts internal SymPy result into a user-friendly string formatted

        for UI output (e.g. replacing '**' with '^', formatting products).
        """
        res_str = str(result_expr)

        # Replace Python exponentiation syntax for clean display
        res_str = res_str.replace("**", "^")

        # Format multiplication spacing for better UI readability (e.g., '5*x' -> '5x')
        res_str = re.sub(r"(\d+)\*([a-zA-Z])", r"\1\2", res_str)

        return res_str

    def _format_latex(self, result_expr: Expr) -> str:
        """Renders mathematical expression into standard LaTeX for UI web math

        viewers (KaTeX/MathJax).
        """
        try:
            return latex(result_expr)
        except Exception:
            return str(result_expr)

    def _error_response(self, message: str) -> SolverErrorResponse:
        """Standardized error structure."""
        return {
            "status": "error",
            "handled_by_sympy": False,
            "message": message,
        }


# Singleton Instance Export
simplify_solver = SimplifySolver()


# ---------------------------------------------------------
# Local Verification / Test Suite
# ---------------------------------------------------------
if __name__ == "__main__":
    print("\n--- Running SimplifySolver Diagnostics ---\n")

    test_cases = [
        "1+1",
        "5*7",
        "20/4",
        "2x+3x",
        "4x+7y-2x+3y",
        "(x+2)^2",
        "expand (x+2)^2",
        "factor x^2+5x+6",
        "simplify sin(x)^2+cos(x)^2",
    ]

    for test in test_cases:
        res = simplify_solver.solve(test)
        print(f"Input:   {test}")
        print(f"Output:  {res}\n")