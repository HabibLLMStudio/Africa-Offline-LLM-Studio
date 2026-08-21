"""
=========================================================
Local LLM Studio - Simplify Domain Solver
Handles expression simplification, basic arithmetic, and algebra.

Author: Habib Aliyu Yunus
=========================================================
"""

import logging
import sympy as sp
from typing import Any, Dict

logger = logging.getLogger("LocalLLMStudio.SimplifySolver")


class SimplifySolver:
    """
    Evaluates arithmetic expressions and simplifies algebraic terms
    using SymPy deterministically without requiring an LLM.
    """

    def solve(self, expression: str, **kwargs) -> Dict[str, Any]:
        """
        Parses and simplifies the math expression.
        Returns a structured dictionary with steps and final result.
        """
        try:
            cleaned_expr = expression.strip()
            parsed_expr = sp.sympify(cleaned_expr)
            simplified_result = sp.simplify(parsed_expr)

            formatted_response = (
                f"**Step 1**\n\n`{cleaned_expr}`\n\n"
                f"**Step 2**\n\n`= {simplified_result}`\n\n"
                f"✅ **Final Answer**\n\n`{simplified_result}`"
            )

            return {
                "status": "success",
                "handled_by_sympy": True,
                "solution": formatted_response,
                "raw_result": str(simplified_result),
            }
        except Exception as e:
            logger.error(f"SimplifySolver evaluation error: {e}")
            return {
                "status": "error",
                "handled_by_sympy": False,
                "message": f"Could not simplify expression: {str(e)}",
            }


# Singleton instance exported for math_router.py
simplify_solver = SimplifySolver()