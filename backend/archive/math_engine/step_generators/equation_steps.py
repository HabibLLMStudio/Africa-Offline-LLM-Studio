"""
=========================================================
Africa Offline LLM Studio
Deterministic Equation Step Generator
=========================================================
"""

from __future__ import annotations
from typing import List, Any
from sympy import Symbol, simplify, latex
from math_engine.result_schema import Step


class EquationStepGenerator:
    """Generates formal, non-conversational mathematical derivation steps."""

    def generate(self, lhs: Any, rhs: Any, target_var: Symbol, solutions: List[Any]) -> List[Step]:
        steps: List[Step] = []

        # Step 1: Initial System Setup
        steps.append(Step(
            title="Set Up Equation",
            explanation=f"Define the equality for target variable ${target_var.name}$.",
            work=[f"{latex(lhs)} = {latex(rhs)}"]
        ))

        # Step 2: Zero Standard Form Transformation
        rearranged = simplify(lhs - rhs)
        steps.append(Step(
            title="Rearrange Terms to Zero Form",
            explanation="Subtract RHS from LHS ($LHS - RHS = 0$).",
            work=[f"{latex(rearranged)} = 0"]
        ))

        # Step 3: Exact Isolation
        sol_strings = [f"{target_var.name} = {latex(sol)}" for sol in solutions]
        steps.append(Step(
            title=f"Isolate Variable {target_var.name}",
            explanation="Apply algebraic inverse operations.",
            work=sol_strings
        ))

        return steps


equation_step_generator = EquationStepGenerator()