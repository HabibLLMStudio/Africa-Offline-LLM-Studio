"""
Africa Offline LLM Studio
Deterministic Equation Solver Engine

Module:
    backend/math_engine/equation_solver.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Description:
    Deterministic equation solver using SymPy CAS.

    Responsibilities:
        - Parse mathematical equations.
        - Detect symbolic variables.
        - Solve equations deterministically.
        - Generate solution steps.
        - Verify solutions symbolically.
        - Return the standard MathResult schema.
"""

from __future__ import annotations

import logging
from typing import Optional

from sympy import Eq, latex, simplify, solve

from math_engine.parser import MathParser
from math_engine.result_schema import MathResult, Verification
from math_engine.step_generators.equation_steps import (
    equation_step_generator,
)


# ============================================================
# LOGGING
# ============================================================

logger = logging.getLogger(
    "LocalLLMStudio.EquationSolver"
)


# ============================================================
# EQUATION SOLVER
# ============================================================

class EquationSolver:
    """
    Deterministic equation solver using SymPy.

    Examples:
        5*x - 8 = 17
        2*x + 3 = 11
        x**2 - 4 = 0
    """

    def __init__(
        self,
        parser: Optional[MathParser] = None,
    ) -> None:
        """
        Initialize the equation solver.

        A centralized MathParser is used so that the
        equation solver follows the same parsing rules
        as the rest of the mathematics engine.
        """

        self.parser = parser or MathParser()

    # ========================================================
    # SOLVE
    # ========================================================

    def solve(
        self,
        expression_str: str,
    ) -> Optional[MathResult]:
        """
        Solve an equation deterministically.

        Parameters
        ----------
        expression_str:
            Raw mathematical equation.

        Returns
        -------
        Optional[MathResult]
            MathResult on success, otherwise None.
        """

        # ----------------------------------------------------
        # Validate input
        # ----------------------------------------------------

        if not isinstance(expression_str, str):
            logger.warning(
                "Equation input must be a string."
            )
            return None

        expression_str = expression_str.strip()

        if not expression_str:
            logger.warning(
                "Equation input is empty."
            )
            return None

        # ----------------------------------------------------
        # Confirm equation structure
        # ----------------------------------------------------

        if "=" not in expression_str:
            logger.warning(
                "Input does not contain '=': %s",
                expression_str,
            )
            return None

        try:
            # ------------------------------------------------
            # Basic mathematical normalization
            # ------------------------------------------------

            clean_expression = (
                expression_str
                .strip()
                .replace("^", "**")
            )

            # ------------------------------------------------
            # Split only once.
            # ------------------------------------------------

            lhs_text, rhs_text = clean_expression.split(
                "=",
                1,
            )

            lhs_text = lhs_text.strip()
            rhs_text = rhs_text.strip()

            if not lhs_text or not rhs_text:
                logger.warning(
                    "Equation has an empty side: %s",
                    expression_str,
                )
                return None

            # ------------------------------------------------
            # Parse using the centralized MathParser
            # ------------------------------------------------

            lhs_expr = self.parser.parse(lhs_text)
            rhs_expr = self.parser.parse(rhs_text)

            if lhs_expr is None or rhs_expr is None:
                logger.warning(
                    "Unable to parse equation: %s",
                    expression_str,
                )
                return None

            # ------------------------------------------------
            # Detect variables
            # ------------------------------------------------

            free_symbols = sorted(
                lhs_expr.free_symbols.union(
                    rhs_expr.free_symbols
                ),
                key=lambda symbol: symbol.name,
            )

            if not free_symbols:
                logger.warning(
                    "No symbolic variables found: %s",
                    expression_str,
                )
                return None

            # ------------------------------------------------
            # Select target variable
            # ------------------------------------------------

            target_var = free_symbols[0]

            # ------------------------------------------------
            # Build symbolic equation
            # ------------------------------------------------

            symbolic_equation = Eq(
                lhs_expr,
                rhs_expr,
            )

            # ------------------------------------------------
            # Solve
            # ------------------------------------------------

            solutions = solve(
                symbolic_equation,
                target_var,
            )

            if not solutions:
                logger.warning(
                    "No solution found: %s",
                    expression_str,
                )
                return None

            primary_solution = solutions[0]

            # ------------------------------------------------
            # Generate deterministic solution steps
            # ------------------------------------------------

            steps = equation_step_generator.generate(
                lhs=lhs_expr,
                rhs=rhs_expr,
                target_var=target_var,
                solutions=solutions,
            )

            # ------------------------------------------------
            # Verify solution
            # ------------------------------------------------

            lhs_value = simplify(
                lhs_expr.subs(
                    target_var,
                    primary_solution,
                )
            )

            rhs_value = simplify(
                rhs_expr.subs(
                    target_var,
                    primary_solution,
                )
            )

            verification_difference = simplify(
                lhs_value - rhs_value
            )

            is_verified = (
                verification_difference == 0
            )

            verification_payload = Verification(
                verified=bool(is_verified),
                details=(
                    "Substituting "
                    f"{target_var.name} = "
                    f"{latex(primary_solution)} "
                    "into the original equation."
                ),
                lhs=latex(lhs_value),
                rhs=latex(rhs_value),
            )

            # ------------------------------------------------
            # Determine equation type
            # ------------------------------------------------

            topic = self._determine_topic(
                lhs_expr,
                rhs_expr,
            )

            # ------------------------------------------------
            # Format answer
            # ------------------------------------------------

            answer = (
                f"{target_var.name} = "
                f"{latex(primary_solution)}"
            )

            # ------------------------------------------------
            # Build standard MathResult
            # ------------------------------------------------

            result = MathResult(
                status="success",
                topic=topic,
                problem=(
                    f"{latex(lhs_expr)} = "
                    f"{latex(rhs_expr)}"
                ),
                objective=(
                    f"Solve for {target_var.name}."
                ),
                given=[
                    (
                        f"Equation: "
                        f"${latex(lhs_expr)} = "
                        f"{latex(rhs_expr)}$"
                    ),
                    (
                        f"Target Variable: "
                        f"${target_var.name}$"
                    ),
                ],
                principle=(
                    "An equation is solved by applying "
                    "valid mathematical operations to "
                    "both sides while preserving equality."
                ),
                steps=steps,
                answer=answer,
                verification=verification_payload,
                concept=(
                    "Equation solving determines the value "
                    "or values of an unknown variable that "
                    "make both sides of an equation equal."
                ),
                common_mistakes=[
                    (
                        "Performing an operation on only "
                        "one side of an equation."
                    ),
                    (
                        "Making sign errors when moving "
                        "terms between sides."
                    ),
                    (
                        "Making arithmetic errors during "
                        "simplification."
                    ),
                    (
                        "Failing to verify the final "
                        "solution."
                    ),
                ],
                exam_tip=(
                    "Apply the same valid operation to both "
                    "sides of an equation and verify the "
                    "answer by substitution."
                ),
                difficulty="Junior Secondary",
                curriculum_mapping=[
                    "WAEC",
                    "NECO",
                    "BECE",
                    "JAMB",
                ],
                estimated_time="2 minutes",
                confidence="100%",
            )

            logger.info(
                "Equation solved successfully: %s",
                expression_str,
            )

            return result

        except Exception as exc:
            logger.exception(
                "Failed to solve equation '%s': %s",
                expression_str,
                exc,
            )
            return None

    # ========================================================
    # TOPIC DETECTION
    # ========================================================

    @staticmethod
    def _determine_topic(
        lhs_expr,
        rhs_expr,
    ) -> str:
        """
        Determine the broad mathematical type of the equation.
        """

        expression = simplify(
            lhs_expr - rhs_expr
        )

        try:
            polynomial = expression.as_poly()

            if polynomial is not None:
                degree = polynomial.degree()

                if degree == 1:
                    return "Linear Equation"

                if degree == 2:
                    return "Quadratic Equation"

                if degree > 2:
                    return "Polynomial Equation"

        except (
            AttributeError,
            TypeError,
            ValueError,
        ):
            pass

        return "Equation"


# ============================================================
# SINGLETON INSTANCE
# ============================================================

equation_solver = EquationSolver()


# ============================================================
# PUBLIC EXPORTS
# ============================================================

__all__ = [
    "EquationSolver",
    "equation_solver",
]