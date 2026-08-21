"""
=========================================================
Integration Solver
Africa Offline LLM Studio
Author: Habib Aliyu Yunus
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, Dict, Optional, Tuple, Union
import sympy as sp
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

logger = logging.getLogger("IntegrationSolver")
TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


class IntegrationSolver:
    """Deterministic integration engine for symbolic calculus operations."""

    def solve(
        self,
        expression: str,
        target_variable: Optional[str] = None,
        limits: Optional[Tuple[Union[int, float, str], Union[int, float, str]]] = None,
    ) -> Dict[str, Any]:
        """Calculates indefinite or definite integrals for algebraic expressions.

        Args:
            expression: Math expression as a string (e.g., "2x", "cos(t)", "x**2").
            target_variable: Symbol to integrate with respect to. Automatically detected if None.
            limits: Optional tuple of (lower_limit, upper_limit) for definite integration.

        Returns:
            Dict containing status, formatted latex/text solution, answer string, and metadata.
        """
        try:
            expression = expression.strip()
            if not expression:
                return self._error("Expression string cannot be empty.")

            # Parse string safely with implicit multiplication support (e.g., '2x' -> '2*x')
            parsed_expr = parse_expr(expression, transformations=TRANSFORMATIONS)
            vars_found = sorted(parsed_expr.free_symbols, key=lambda s: s.name)

            # Determine variable of integration
            if target_variable:
                sym = sp.Symbol(target_variable)
            elif vars_found:
                sym = vars_found[0]
            else:
                sym = sp.Symbol("x")  # Fallback for constant integration like '∫ 5 dx'

            # Perform Integration (Definite vs Indefinite)
            if limits:
                lower, upper = parse_expr(str(limits[0])), parse_expr(str(limits[1]))
                result = sp.integrate(parsed_expr, (sym, lower, upper))
                solution_str = f"∫[{lower} to {upper}] ({parsed_expr}) d{sym.name} = {result}"
                is_definite = True
            else:
                result = sp.integrate(parsed_expr, sym)
                solution_str = f"∫ ({parsed_expr}) d{sym.name} = {result} + C"
                is_definite = False

            return {
                "status": "success",
                "solution": solution_str,
                "result": str(result),
                "answer": f"{result}" if is_definite else f"{result} + C",
                "variable": sym.name,
                "is_definite": is_definite,
                "latex": sp.latex(result),
                "handled_by_sympy": True,
            }

        except Exception as exc:
            logger.exception("Failed to compute integral for expression: %s", expression)
            return self._error(f"Invalid integration expression: {str(exc)}")

    def _error(self, message: str) -> Dict[str, Any]:
        """Returns a standardized error payload."""
        return {
            "status": "error",
            "message": message,
            "handled_by_sympy": False,
        }


integration_solver = IntegrationSolver()