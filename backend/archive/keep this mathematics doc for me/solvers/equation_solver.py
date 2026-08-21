"""
=========================================================
Africa Offline LLM Studio
Modular Equation Solver V3.0 (Structured Output)
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, Dict, List, Optional
from sympy import Eq, solve
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

logger = logging.getLogger("EquationSolver")
TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


class EquationSolver:
    """Deterministic equation solver returning structured textual explanations."""

    def solve(
        self, expression: str, target_variable: Optional[str] = None
    ) -> Dict[str, Any]:
        """Parses and solves an algebraic equation, returning step-by-step progress.

        Args:
            expression: The equation string containing an '=' sign (e.g., "2x + 5 = 15").
            target_variable: Optional symbol name to solve for. Defaults to the first free symbol.

        Returns:
            Dict containing status, formatted solution steps, answer string, and metadata.
        """
        try:
            expression = expression.strip()
            if "=" not in expression:
                return self._error("Equation must contain an '=' sign.")

            left_text, right_text = expression.split("=", 1)

            # Parse LHS and RHS with implicit multiplication support (e.g., '2x' -> '2*x')
            lhs = parse_expr(left_text.strip(), transformations=TRANSFORMATIONS)
            rhs = parse_expr(right_text.strip(), transformations=TRANSFORMATIONS)

            equation = Eq(lhs, rhs)
            vars_found = sorted(equation.free_symbols, key=lambda s: s.name)

            if not vars_found:
                return self._error("No free variables detected in the equation.")

            # Identify target symbol dynamically or fall back to specified/first symbol
            if target_variable:
                target_sym = next(
                    (s for s in vars_found if s.name == target_variable), vars_found[0]
                )
            else:
                target_sym = vars_found[0]

            var_name = target_sym.name
            solutions = solve(equation, target_sym)

            if not solutions:
                return self._error(f"No solutions found for variable '{var_name}'.")

            primary_solution = solutions[0]

            # Construct structured steps
            steps: List[str] = [
                "Step 1: Original equation",
                f"{lhs} = {rhs}",
                "",
                f"Step 2: Solve for {var_name}",
                f"{var_name} = {primary_solution}",
                "",
                "Final Answer",
                f"{var_name} = {primary_solution}",
            ]

            return {
                "status": "success",
                "solution": "\n".join(steps),
                "answer": f"{var_name} = {primary_solution}",
                "handled_by_sympy": True,
            }

        except Exception as exc:
            logger.exception("Equation solver encountered an error processing: %s", expression)
            return self._error(str(exc))

    def _error(self, message: str) -> Dict[str, Any]:
        """Helper to return a standardized error payload."""
        return {
            "status": "error",
            "message": message,
            "handled_by_sympy": False,
        }


equation_solver = EquationSolver()