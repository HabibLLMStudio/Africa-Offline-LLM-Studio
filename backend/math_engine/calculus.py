"""
=========================================================
Africa Offline LLM Studio
Calculus Engine
=========================================================

Author:
    Habib Aliyu Yunus

Purpose:
    Compatibility facade for differentiation and
    integration operations.

Architecture:
    The specialized differentiation and integration
    solvers remain the authoritative implementations.

=========================================================
"""

from __future__ import annotations

from typing import Any, Dict

from math_engine.solvers.differentiation_solver import (
    differentiation_solver,
)
from math_engine.solvers.integration_solver import (
    integration_solver,
)


class CalculusEngine:
    """
    Compatibility facade for calculus operations.

    The specialized solvers are responsible for the
    actual mathematical computation.
    """

    def __init__(self) -> None:
        """Initialize the calculus facade."""

        self.differentiation_solver = differentiation_solver
        self.integration_solver = integration_solver

    # --------------------------------------------------
    # DIFFERENTIATION
    # --------------------------------------------------

    def differentiate(
        self,
        question: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Differentiate a mathematical expression.

        Parameters
        ----------
        question:
            Mathematical expression to differentiate.

        **kwargs:
            Additional solver options.

        Returns
        -------
        Dict[str, Any]
            Standardized differentiation result.
        """

        return self.differentiation_solver.solve(
            question,
            **kwargs,
        )

    # --------------------------------------------------
    # INTEGRATION
    # --------------------------------------------------

    def integrate(
        self,
        question: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Integrate a mathematical expression.

        Parameters
        ----------
        question:
            Mathematical expression or integration request.

        **kwargs:
            Additional solver options.

        Returns
        -------
        Dict[str, Any]
            Standardized integration result.
        """

        return self.integration_solver.solve(
            question,
            **kwargs,
        )


calculus_engine = CalculusEngine()


def differentiate(
    question: str,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Public differentiation function.
    """

    return calculus_engine.differentiate(
        question,
        **kwargs,
    )


def integrate(
    question: str,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Public integration function.
    """

    return calculus_engine.integrate(
        question,
        **kwargs,
    )


__all__ = [
    "CalculusEngine",
    "calculus_engine",
    "differentiate",
    "integrate",
]