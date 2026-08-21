"""
=========================================================
Calculus Solver
Africa Offline LLM Studio
Author: Habib Aliyu Yunus
=========================================================
"""

from __future__ import annotations

from typing import Any, Dict

from backend.math_engine.solvers.differentiation_solver import differentiation_solver
from backend.math_engine.solvers.integration_solver import integration_solver


class CalculusSolver:
    """
    Orchestrates deterministic calculus operations.

    This solver delegates actual mathematics to the
    specialized differentiation and integration solvers.
    """

    def solve(
        self,
        expression: str,
        operation: str,
        **kwargs,
    ) -> Dict[str, Any]:

        operation = operation.lower().strip()

        if operation == "differentiate":
            return differentiation_solver.solve(
                expression,
                **kwargs,
            )

        if operation == "integrate":
            return integration_solver.solve(
                expression,
                **kwargs,
            )

        return {
            "status": "error",
            "handled_by_sympy": False,
            "intent": "calculus",
            "message": f"Unsupported calculus operation: {operation}",
        }


calculus_solver = CalculusSolver()