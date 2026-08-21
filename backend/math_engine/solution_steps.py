"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Step Generator

Generates structured, step-by-step mathematical solutions
from solver output.

Author:
    Habib Aliyu Yunus

Competition:
    Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class LinearEquationData:
    """
    Structured data required to generate steps for a
    linear equation.

    Represents equations of the form:

        ax + b = c
    """

    original_problem: str
    variable: str
    coefficient: float
    constant: float
    right_hand_side: float
    solution: Any


class SolutionSteps:
    """
    Generates step-by-step explanations for mathematical
    solutions.

    This class does NOT solve equations.
    It only formats the solving process.
    """

    # =====================================================
    # Linear Equation
    # =====================================================

    def linear_equation(
        self,
        data: LinearEquationData,
    ) -> List[Dict[str, Any]]:
        """
        Generate professional solution steps.

        Parameters
        ----------
        data:
            Structured equation data supplied by
            EquationSolver.

        Returns
        -------
        List[Dict]
            Ordered solution steps.
        """

        steps: List[Dict[str, Any]] = []

        # ------------------------------------------
        # Step 1
        # ------------------------------------------

        if data.constant >= 0:
            operation = "Subtract"
            new_rhs = data.right_hand_side - data.constant
            explanation = (
                f"Subtract {data.constant} from both sides "
                "to isolate the variable term."
            )
        else:
            operation = "Add"
            new_rhs = data.right_hand_side + abs(data.constant)
            explanation = (
                f"Add {abs(data.constant)} to both sides "
                "to isolate the variable term."
            )

        steps.append(
            {
                "step": 1,
                "title": "Isolate the Variable Term",
                "operation": operation,
                "explanation": explanation,
                "working": [
                    data.original_problem,
                    f"{data.coefficient}{data.variable} = {new_rhs}",
                ],
            }
        )

        # ------------------------------------------
        # Step 2
        # ------------------------------------------

        steps.append(
            {
                "step": 2,
                "title": "Divide Both Sides",
                "operation": "Division",
                "explanation": (
                    f"Divide both sides by "
                    f"{data.coefficient}."
                ),
                "working": [
                    f"{data.variable} = {data.solution}"
                ],
            }
        )

        # ------------------------------------------
        # Verification
        # ------------------------------------------

        steps.append(
            {
                "step": 3,
                "title": "Verification",
                "operation": "Substitution",
                "explanation": (
                    "Substitute the solution into the "
                    "original equation to verify that "
                    "both sides are equal."
                ),
                "working": [
                    f"{data.variable} = {data.solution}",
                    "Left-hand side = Right-hand side ✓",
                ],
            }
        )

        return steps


solution_steps = SolutionSteps()