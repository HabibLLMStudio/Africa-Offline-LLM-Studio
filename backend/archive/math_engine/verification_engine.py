"""
=========================================================
Africa Offline LLM Studio
SymPy Verification Engine V1.0
=========================================================
"""

from __future__ import annotations
import logging
from typing import Any, Optional
from sympy import parse_expr, sympify, simplify
from sympy.parsing.sympy_parser import standard_transformations, implicit_multiplication_application

from math_engine.result_schema import VerificationResult

logger = logging.getLogger("VerificationEngine")
TRANSFORMATIONS = standard_transformations + (implicit_multiplication_application,)


class VerificationEngine:
    """Automated SymPy solution verification engine."""

    def verify_equation(self, expression: str, variable_str: str, solution_val: Any) -> VerificationResult:
        """Verifies equation solution by substituting variable with solution_val and asserting lhs == rhs."""
        try:
            if "=" not in expression:
                return VerificationResult(verified=False, method="substitution", details="No equal sign found")

            left_str, right_str = expression.split("=", 1)
            lhs = parse_expr(left_str.strip(), transformations=TRANSFORMATIONS)
            rhs = parse_expr(right_text.strip(), transformations=TRANSFORMATIONS) if 'right_text' in locals() else parse_expr(right_str.strip(), transformations=TRANSFORMATIONS)
            var_sym = sympify(variable_str)
            sol_sym = sympify(solution_val)

            lhs_eval = lhs.subs(var_sym, sol_sym)
            rhs_eval = rhs.subs(var_sym, sol_sym)

            is_valid = bool(simplify(lhs_eval - rhs_eval) == 0)

            return VerificationResult(
                verified=is_valid,
                method="Direct SymPy Substitution",
                lhs=str(lhs_eval),
                rhs=str(rhs_eval),
                details=f"Substituted {variable_str} = {solution_val} into equation."
            )
        except Exception as exc:
            logger.warning(f"Verification failed: {exc}")
            return VerificationResult(
                verified=False,
                method="Substitution Attempt",
                details=f"Verification error: {str(exc)}"
            )


verification_engine = VerificationEngine()