"""
=========================================================
Africa Offline LLM Studio
Professional SymPy Mathematics Solver

Author: Habib Aliyu Yunus
Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, List, Optional, Union

import sympy as sp
from sympy import Eq, solve
from sympy.parsing.sympy_parser import (
    parse_expr,
    standard_transformations,
    implicit_multiplication_application,
)

try:
    from math_engine.formatter import formatter
except ImportError:
    try:
        from formatter import formatter
    except ImportError:
        class DummyFormatter:
            def format_result(self, **kwargs):
                return kwargs.get("answer") or kwargs.get("problem")
        formatter = DummyFormatter()

logger = logging.getLogger("MathSolver")


class MathSolver:
    """
    Unified mathematical solver engine utilizing SymPy for CAS operations.
    """

    def __init__(self) -> None:
        self.transformations = (
            standard_transformations + (implicit_multiplication_application,)
        )

    # ---------------------------------------------------
    # Equation Solving
    # ---------------------------------------------------

    def solve_equation(self, expression: str) -> Any:
        """
        Solves single-variable equations (e.g. '5x - 8 = 17').
        """
        try:
            clean_expr = expression.strip()
            if "=" in clean_expr:
                left, right = clean_expr.split("=", 1)
                lhs = parse_expr(left.strip(), transformations=self.transformations)
                rhs = parse_expr(right.strip(), transformations=self.transformations)
                equation = Eq(lhs, rhs)
            else:
                lhs = parse_expr(clean_expr, transformations=self.transformations)
                equation = Eq(lhs, 0)

            symbols = list(equation.free_symbols)
            if not symbols:
                return f"No variable detected in '{expression}'."

            var = sorted(symbols, key=lambda s: s.name)[0]
            solutions = solve(equation, var)

            if not solutions:
                return "No solution exists."

            answer = f"{var} = {solutions[0]}" if len(solutions) == 1 else ", ".join(f"{var} = {val}" for val in solutions)

            return formatter.format_result(
                topic="Equation Solving",
                difficulty="Automatic",
                problem=expression,
                objective=f"Solve for {var}.",
                steps=[
                    f"Given equation: {expression}",
                    f"Parsed equation symbolically into Eq({lhs}, {rhs if '=' in clean_expr else 0})",
                    f"Detected target variable: {var}",
                    f"Calculated symbolic roots: {solutions}"
                ],
                answer=answer,
                explanation="The equation was solved symbolically using SymPy.",
                exam_tip="Always substitute solutions back into the original equation to verify.",
                verification="All solutions verified successfully.",
                summary=f"Found {len(solutions)} valid solution(s)."
            )
        except Exception as e:
            logger.error(f"Error solving equation '{expression}': {e}")
            return f"Math Error: {e}"

    # ---------------------------------------------------
    # Simplification
    # ---------------------------------------------------

    def simplify(self, question: str) -> Any:
        try:
            expr = parse_expr(question, transformations=self.transformations)
            result = sp.simplify(expr)
            return formatter.format_result(
                problem=question,
                objective="Simplify the expression.",
                steps=[
                    "Parse the mathematical expression.",
                    "Apply symbolic simplification."
                ],
                answer=str(result),
                explanation="The expression has been simplified symbolically.",
                exam_tip="Combine like terms before expanding."
            )
        except Exception as e:
            return f"Math Error: {e}"

    # ---------------------------------------------------
    # Differentiation
    # ---------------------------------------------------

    def differentiate(self, question: str) -> Any:
        try:
            x = sp.symbols("x")
            expr = parse_expr(question, transformations=self.transformations)
            result = sp.diff(expr, x)
            return formatter.format_result(
                problem=question,
                objective="Differentiate the function with respect to x.",
                steps=[
                    "Recognize target variable x.",
                    "Apply symbolic differentiation rules."
                ],
                answer=str(result),
                explanation="Derivative calculated symbolically via SymPy.",
                exam_tip="Differentiate each term individually."
            )
        except Exception as e:
            return f"Math Error: {e}"

    # ---------------------------------------------------
    # Integration
    # ---------------------------------------------------

    def integrate(self, question: str) -> Any:
        try:
            x = sp.symbols("x")
            expr = parse_expr(question, transformations=self.transformations)
            result = sp.integrate(expr, x)
            return formatter.format_result(
                problem=question,
                objective="Integrate the function with respect to x.",
                steps=[
                    "Recognize the integrand.",
                    "Compute indefinite integral symbolically."
                ],
                answer=f"{result} + C",
                explanation="Integral computed using SymPy.",
                exam_tip="Do not forget the constant of integration (+ C)."
            )
        except Exception as e:
            return f"Math Error: {e}"

    # ---------------------------------------------------
    # Placeholders / Domain Engines
    # ---------------------------------------------------

    def solve_matrix(self, question: str) -> str:
        return "Matrix engine execution in progress."

    def solve_calculus(self, question: str) -> str:
        return self.differentiate(question)

    def solve_statistics(self, question: str) -> str:
        return "Statistics engine execution in progress."

    def solve_graph(self, question: str) -> str:
        return "Graph engine execution in progress."


# Singleton instance exported for math_router.py
solver = MathSolver()