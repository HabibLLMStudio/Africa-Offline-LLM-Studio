"""
=========================================================
Africa Offline LLM Studio
Professional Integration Solver
=========================================================

Author:
    Habib Aliyu Yunus

Purpose:
    Professional symbolic integration engine for the
    Africa Offline LLM Studio mathematics subsystem.

Features:
    - Indefinite integration
    - Definite integration
    - Implicit multiplication
    - User-friendly ^ exponent notation
    - Automatic variable detection
    - SymPy symbolic computation
    - LaTeX output
    - Standardized result structure
    - Integration verification
    - Public solver interface
    - Standalone module testing

Examples:
    x^2
    2x
    x^3 + 2x
    sin(x)
    cos(x)
    exp(x)
    1/x
    sqrt(x)
    x^2 from 0 to 2

=========================================================
"""

from __future__ import annotations

import logging
import re
from typing import Any, Dict, Optional

import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


logger = logging.getLogger(__name__)


class IntegrationSolver:
    """
    Professional symbolic integration solver.

    This class provides a single, standardized interface
    for indefinite and definite integration.
    """

    SOLVER_NAME = "integration"
    SOLVER_VERSION = "1.0.0"

    def __init__(self) -> None:
        """
        Initialize the integration solver.
        """

        self.transformations = (
            standard_transformations
            + (
                convert_xor,
                implicit_multiplication_application,
            )
        )

    # ==================================================
    # PUBLIC SOLVER
    # ==================================================

    def solve(
        self,
        expression: str,
        **kwargs: Any,
    ) -> Dict[str, Any]:
        """
        Solve an integration problem.

        Parameters
        ----------
        expression:
            Mathematical expression or definite integration
            request.

        **kwargs:
            Reserved for future solver options.

        Returns
        -------
        Dict[str, Any]
            Standardized integration result.
        """

        original_expression = expression

        try:
            if not isinstance(expression, str):
                raise TypeError(
                    "Integration expression must be a string."
                )

            expression = expression.strip()

            if not expression:
                raise ValueError(
                    "Integration expression cannot be empty."
                )

            (
                normalized_expression,
                lower_limit,
                upper_limit,
            ) = self._parse_limits(expression)

            is_definite = (
                lower_limit is not None
                and upper_limit is not None
            )

            expr = self._parse_expression(
                normalized_expression
            )

            variable = self._detect_variable(
                expr,
                kwargs.get("variable"),
            )

            if is_definite:
                result = sp.integrate(
                    expr,
                    (variable, lower_limit, upper_limit),
                )

                result = sp.simplify(result)

                answer = str(result)

                solution = self._build_definite_solution(
                    normalized_expression=normalized_expression,
                    variable=variable,
                    lower_limit=lower_limit,
                    upper_limit=upper_limit,
                    result=result,
                )

            else:
                result = sp.integrate(
                    expr,
                    variable,
                )

                result = sp.simplify(result)

                answer = f"{result} + C"

                solution = self._build_indefinite_solution(
                    normalized_expression=normalized_expression,
                    variable=variable,
                    result=result,
                )

            verification = self._verify(
                expr=expr,
                variable=variable,
                result=result,
                is_definite=is_definite,
                lower_limit=lower_limit,
                upper_limit=upper_limit,
            )

            return {
                "status": "success",
                "solution": solution,
                "result": str(result),
                "answer": answer,
                "variable": str(variable),
                "is_definite": is_definite,
                "latex": sp.latex(result),
                "handled_by_sympy": True,
                "intent": "integrate",
                "operation": "integrate",
                "expression": original_expression,
                "normalized_expression": normalized_expression,
                "verification": verification,
                "solver": self.SOLVER_NAME,
                "solver_version": self.SOLVER_VERSION,
                "message": None,
            }

        except Exception as exc:
            logger.exception(
                "Integration failed for expression: %r",
                original_expression,
            )

            return {
                "status": "error",
                "solution": "",
                "result": None,
                "answer": None,
                "variable": None,
                "is_definite": False,
                "latex": None,
                "handled_by_sympy": False,
                "intent": "integrate",
                "operation": "integrate",
                "expression": original_expression,
                "normalized_expression": None,
                "verification": {
                    "verified": False,
                    "method": "Symbolic verification",
                    "message": str(exc),
                },
                "solver": self.SOLVER_NAME,
                "solver_version": self.SOLVER_VERSION,
                "message": str(exc),
            }

    # ==================================================
    # EXPRESSION PARSING
    # ==================================================

    def _parse_expression(
        self,
        expression: str,
    ) -> sp.Expr:
        """
        Parse a mathematical expression safely using
        SymPy transformations.

        Supports:

            x^2
            2x
            5(x + 1)
            sin(x)
            cos(x)
            exp(x)
            log(x)
            sqrt(x)
        """

        expression = expression.strip()

        local_dict = {
            "pi": sp.pi,
            "e": sp.E,
            "E": sp.E,
            "I": sp.I,
            "sin": sp.sin,
            "cos": sp.cos,
            "tan": sp.tan,
            "cot": sp.cot,
            "sec": sp.sec,
            "csc": sp.csc,
            "asin": sp.asin,
            "acos": sp.acos,
            "atan": sp.atan,
            "sinh": sp.sinh,
            "cosh": sp.cosh,
            "tanh": sp.tanh,
            "exp": sp.exp,
            "log": sp.log,
            "ln": sp.log,
            "sqrt": sp.sqrt,
        }

        return parse_expr(
            expression,
            transformations=self.transformations,
            local_dict=local_dict,
            evaluate=True,
        )

    # ==================================================
    # LIMIT PARSING
    # ==================================================

    def _parse_limits(
        self,
        expression: str,
    ) -> tuple[str, Optional[sp.Expr], Optional[sp.Expr]]:
        """
        Detect definite integration syntax.

        Supported forms include:

            x^2 from 0 to 2
            x^2 from 1 to 5
            sin(x) from 0 to pi
        """

        pattern = re.compile(
            r"^\s*(.*?)\s+from\s+(.+?)\s+to\s+(.+?)\s*$",
            re.IGNORECASE,
        )

        match = pattern.match(expression)

        if not match:
            return expression.strip(), None, None

        integrand = match.group(1).strip()
        lower_text = match.group(2).strip()
        upper_text = match.group(3).strip()

        if not integrand:
            raise ValueError(
                "The integrand cannot be empty."
            )

        lower_limit = self._parse_limit_value(
            lower_text
        )

        upper_limit = self._parse_limit_value(
            upper_text
        )

        return (
            integrand,
            lower_limit,
            upper_limit,
        )

    def _parse_limit_value(
        self,
        value: str,
    ) -> sp.Expr:
        """
        Parse an integration limit.

        Examples:

            0
            2
            pi
            2*pi
            1/2
        """

        return self._parse_expression(value)

    # ==================================================
    # VARIABLE DETECTION
    # ==================================================

    def _detect_variable(
        self,
        expression: sp.Expr,
        variable: Any = None,
    ) -> sp.Symbol:
        """
        Detect the integration variable.

        If a variable is explicitly supplied, use it.

        Otherwise:
            - use the only free symbol;
            - if multiple symbols exist, use the first
              symbol in sorted order;
            - if no symbol exists, default to x.
        """

        if variable is not None:
            if isinstance(variable, sp.Symbol):
                return variable

            return sp.Symbol(str(variable))

        symbols = sorted(
            expression.free_symbols,
            key=lambda symbol: str(symbol),
        )

        if not symbols:
            return sp.Symbol("x")

        return symbols[0]

    # ==================================================
    # SOLUTION FORMATTING
    # ==================================================

    def _build_indefinite_solution(
        self,
        normalized_expression: str,
        variable: sp.Symbol,
        result: sp.Expr,
    ) -> str:
        """
        Build a readable indefinite integration solution.
        """

        return (
            f"Step 1: Given\n"
            f"∫ ({normalized_expression}) d{variable}\n\n"
            f"Step 2: Integrate\n"
            f"{result}\n\n"
            f"Final Answer\n"
            f"{result} + C"
        )

    def _build_definite_solution(
        self,
        normalized_expression: str,
        variable: sp.Symbol,
        lower_limit: sp.Expr,
        upper_limit: sp.Expr,
        result: sp.Expr,
    ) -> str:
        """
        Build a readable definite integration solution.
        """

        return (
            f"Step 1: Given\n"
            f"∫ {normalized_expression} d{variable}\n\n"
            f"Step 2: Apply the limits\n"
            f"Lower limit = {lower_limit}\n"
            f"Upper limit = {upper_limit}\n\n"
            f"Step 3: Evaluate\n"
            f"{result}\n\n"
            f"Final Answer\n"
            f"{result}"
        )

    # ==================================================
    # VERIFICATION
    # ==================================================

    def _verify(
        self,
        expr: sp.Expr,
        variable: sp.Symbol,
        result: sp.Expr,
        is_definite: bool,
        lower_limit: Optional[sp.Expr],
        upper_limit: Optional[sp.Expr],
    ) -> Dict[str, Any]:
        """
        Verify the integration result symbolically.

        For indefinite integration:

            d/dx(F(x)) = f(x)

        For definite integration:

            Verify the antiderivative and then verify
            evaluation of the limits.
        """

        try:
            if is_definite:
                antiderivative = sp.integrate(
                    expr,
                    variable,
                )

                derivative = sp.diff(
                    antiderivative,
                    variable,
                )

                derivative_check = sp.simplify(
                    derivative - expr
                ) == 0

                evaluated = sp.simplify(
                    antiderivative.subs(
                        variable,
                        upper_limit,
                    )
                    - antiderivative.subs(
                        variable,
                        lower_limit,
                    )
                )

                definite_check = (
                    sp.simplify(
                        evaluated - result
                    )
                    == 0
                )

                verified = (
                    derivative_check
                    and definite_check
                )

                return {
                    "verified": verified,
                    "method": (
                        "Symbolic SymPy verification"
                    ),
                    "derivative_check": derivative_check,
                    "definite_evaluation_check": (
                        definite_check
                    ),
                    "expected_integrand": str(expr),
                    "computed_derivative": str(
                        derivative
                    ),
                    "computed_result": str(
                        evaluated
                    ),
                }

            derivative = sp.diff(
                result,
                variable,
            )

            verified = (
                sp.simplify(
                    derivative - expr
                )
                == 0
            )

            return {
                "verified": verified,
                "method": (
                    "Symbolic SymPy verification"
                ),
                "expected_integrand": str(expr),
                "computed_derivative": str(
                    derivative
                ),
            }

        except Exception as exc:
            return {
                "verified": False,
                "method": (
                    "Symbolic SymPy verification"
                ),
                "message": str(exc),
            }


# ======================================================
# GLOBAL SOLVER INSTANCE
# ======================================================

integration_solver = IntegrationSolver()


# ======================================================
# PUBLIC FUNCTION
# ======================================================

def solve(
    expression: str,
    **kwargs: Any,
) -> Dict[str, Any]:
    """
    Public integration solver function.
    """

    return integration_solver.solve(
        expression,
        **kwargs,
    )


# ======================================================
# STANDALONE TEST
# ======================================================

if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(name)s - "
            "%(levelname)s - "
            "%(message)s"
        ),
    )

    test_expressions = [
        "x^2",
        "2*x",
        "2x",
        "x^3 + 2*x",
        "sin(x)",
        "cos(x)",
        "exp(x)",
        "1/x",
        "sqrt(x)",
        "x^2 from 0 to 2",
        "sin(x) from 0 to pi",
    ]

    print()
    print("=" * 70)
    print(
        "AFRICA OFFLINE LLM STUDIO - "
        "INTEGRATION SOLVER TEST"
    )
    print("=" * 70)

    for expression in test_expressions:
        print()
        print("-" * 70)
        print("Expression:", expression)
        print("-" * 70)

        result = integration_solver.solve(
            expression
        )

        print("Status:", result.get("status"))
        print("Result:", result.get("result"))
        print("Answer:", result.get("answer"))
        print("Variable:", result.get("variable"))
        print(
            "Definite:",
            result.get("is_definite"),
        )
        print("LaTeX:", result.get("latex"))

        verification = result.get(
            "verification",
            {},
        )

        print(
            "Verified:",
            verification.get("verified"),
        )

    print()
    print("=" * 70)
    print(
        "INTEGRATION SOLVER TEST COMPLETED"
    )
    print("=" * 70)