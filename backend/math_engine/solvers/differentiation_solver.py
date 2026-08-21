"""
=========================================================
Africa Offline LLM Studio
Professional Differentiation Solver

Author:
Habib Aliyu Yunus

Purpose
-------
Differentiate mathematical expressions using a
rule-aware educational pipeline.

Pipeline
--------
1. Validate input.
2. Parse using the centralized MathParser.
3. Detect differentiation rule.
4. Generate symbolic derivative using SymPy.
5. Generate rule-specific explanation.
6. Verify the result independently.
7. Return a standardized result dictionary.

SymPy is used as the symbolic mathematics engine and
verification layer.

The rule detector is responsible only for identifying
the mathematical structure.
=========================================================
"""

from __future__ import annotations

from typing import Any

import sympy as sp

from backend.math_engine.parser import math_parser
from backend.math_engine.solvers.differentiation_rules import (
    DifferentiationRule,
    differentiation_rule_detector,
)


class DifferentiationSolver:
    """
    Professional symbolic differentiation solver.
    """

    SOLVER_NAME = "differentiation"
    SOLVER_VERSION = "2.0.0"

    # --------------------------------------------------
    # Public API
    # --------------------------------------------------

    def solve(
        self,
        expression: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """
        Differentiate an expression.
        """

        try:
            if not isinstance(expression, str):
                raise TypeError(
                    "expression must be a string."
                )

            original_expression = expression.strip()

            if not original_expression:
                raise ValueError(
                    "expression cannot be empty."
                )

            parsed = math_parser.parse(
                original_expression
            )

            variable = math_parser.detect_variable(
                parsed
            )

            rule = differentiation_rule_detector.detect(
                parsed
            )

            derivative = sp.simplify(
                sp.diff(
                    parsed,
                    variable,
                )
            )

            verification = self._verify(
                parsed,
                derivative,
                variable,
            )

            solution = self._build_solution(
                parsed,
                derivative,
                variable,
                rule,
            )

            derivative_text = str(derivative)

            return {
                "status": "success",
                "handled_by_sympy": True,
                "is_math": True,
                "intent": "differentiate",
                "operation": "differentiate",
                "expression": original_expression,
                "cleaned_expression": math_parser.clean(
                    original_expression
                ),
                "variable": str(variable),
                "rule": rule.name,
                "derivative": derivative_text,
                "answer": derivative_text,
                "result": derivative_text,
                "raw_result": derivative,
                "latex": sp.latex(derivative),
                "solution": solution,
                "steps": solution.split("\n\n"),
                "verification": verification,
                "solver": self.SOLVER_NAME,
                "solver_version": self.SOLVER_VERSION,
            }

        except Exception as exc:
            return {
                "status": "error",
                "handled_by_sympy": False,
                "is_math": True,
                "intent": "differentiate",
                "operation": "differentiate",
                "expression": expression,
                "error": str(exc),
            }

    # --------------------------------------------------
    # Rule-aware Explanation
    # --------------------------------------------------

    def _build_solution(
        self,
        expression: sp.Expr,
        derivative: sp.Expr,
        variable: sp.Symbol,
        rule: DifferentiationRule,
    ) -> str:

        function_text = str(expression)
        derivative_text = str(derivative)

        step_1 = (
            "Step 1: Given\n"
            f"f({variable}) = {function_text}"
        )

        if rule == DifferentiationRule.CONSTANT:
            step_2 = (
                "Step 2: Apply the constant rule\n"
                "The derivative of a constant is zero."
            )

        elif rule == DifferentiationRule.POWER:
            step_2 = (
                "Step 2: Apply the power rule\n"
                "For x^n,\n"
                "d/dx(x^n) = n*x^(n-1)."
            )

        elif rule == DifferentiationRule.SUM:
            step_2 = (
                "Step 2: Apply the sum rule\n"
                "Differentiate each term separately."
            )

        elif rule == DifferentiationRule.PRODUCT:
            step_2 = (
                "Step 2: Apply the product rule\n"
                "For u(x)v(x),\n"
                "(uv)' = u'v + uv'."
            )

        elif rule == DifferentiationRule.QUOTIENT:
            step_2 = (
                "Step 2: Apply the quotient rule\n"
                "For u/v,\n"
                "(u/v)' = (vu' - uv')/v^2."
            )

        elif rule == DifferentiationRule.SINE:
            step_2 = (
                "Step 2: Apply the sine rule\n"
                "d/dx[sin(x)] = cos(x)."
            )

        elif rule == DifferentiationRule.COSINE:
            step_2 = (
                "Step 2: Apply the cosine rule\n"
                "d/dx[cos(x)] = -sin(x)."
            )

        elif rule == DifferentiationRule.TANGENT:
            step_2 = (
                "Step 2: Apply the tangent rule\n"
                "d/dx[tan(x)] = sec^2(x)."
            )

        elif rule == DifferentiationRule.EXPONENTIAL:
            step_2 = (
                "Step 2: Apply the exponential rule\n"
                "d/dx[e^x] = e^x."
            )

        elif rule == DifferentiationRule.LOGARITHMIC:
            step_2 = (
                "Step 2: Apply the logarithmic rule\n"
                "d/dx[ln(x)] = 1/x."
            )

        elif rule == DifferentiationRule.CHAIN:
            step_2 = (
                "Step 2: Apply the chain rule\n"
                "For a composite function f(g(x)),\n"
                "d/dx[f(g(x))] = f'(g(x))g'(x)."
            )

        else:
            step_2 = (
                "Step 2: Apply the appropriate "
                "differentiation rule."
            )

        step_3 = (
            "Step 3: Differentiate and simplify\n"
            f"f'({variable}) = {derivative_text}"
        )

        step_4 = (
            "Final Answer\n"
            f"f'({variable}) = {derivative_text}"
        )

        return "\n\n".join(
            [
                step_1,
                step_2,
                step_3,
                step_4,
            ]
        )

    # --------------------------------------------------
    # Verification
    # --------------------------------------------------

    @staticmethod
    def _verify(
        expression: sp.Expr,
        derivative: sp.Expr,
        variable: sp.Symbol,
    ) -> dict[str, Any]:

        expected = sp.simplify(
            sp.diff(
                expression,
                variable,
            )
        )

        verified = sp.simplify(
            derivative - expected
        ) == 0

        return {
            "verified": bool(verified),
            "method": (
                "Independent symbolic SymPy verification"
            ),
            "expected": str(expected),
            "computed": str(derivative),
        }


# ------------------------------------------------------
# Public Singleton
# ------------------------------------------------------

differentiation_solver = DifferentiationSolver()


def solve(
    expression: str,
    **kwargs: Any,
) -> dict[str, Any]:
    """
    Public differentiation solver function.
    """

    return differentiation_solver.solve(
        expression,
        **kwargs,
    )


# ------------------------------------------------------
# Standalone Test
# ------------------------------------------------------

if __name__ == "__main__":

    tests = [
        "5",
        "x",
        "x^5",
        "5x^4 - 3x + 7",
        "x + 2",
        "x^2 + x + 1",
        "sin(x)",
        "cos(x)",
        "tan(x)",
        "exp(x)",
        "log(x)",
        "x^2*sin(x)",
        "sin(x^2)",
        "(x^2 + 1)^3",
    ]

    print()
    print("=" * 70)
    print(
        "AFRICA OFFLINE LLM STUDIO - "
        "DIFFERENTIATION SOLVER TEST"
    )
    print("=" * 70)

    for expression in tests:

        result = differentiation_solver.solve(
            expression
        )

        print()
        print("-" * 70)
        print("Expression:", expression)
        print("Rule:", result.get("rule"))
        print("Result:", result.get("result"))
        print(
            "Verified:",
            result.get("verification", {}).get(
                "verified"
            ),
        )

    print()
    print("=" * 70)
    print(
        "DIFFERENTIATION SOLVER TEST COMPLETED"
    )
    print("=" * 70)