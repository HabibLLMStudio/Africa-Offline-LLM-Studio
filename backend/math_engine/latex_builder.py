"""
=========================================================
Africa Offline LLM Studio
Professional LaTeX Builder V2.1

Author: Habib Aliyu Yunus
Version: 2.1.0

Utility class for converting SymPy mathematical objects 
and raw expressions into formatted LaTeX blocks or inline math.
=========================================================
"""

from __future__ import annotations

import logging
from typing import Any, Union, Optional
from sympy import latex, Eq, MatrixBase, Basic, sympify

logger = logging.getLogger("LatexBuilder")


class LatexBuilder:
    """
    Renders SymPy objects, equations, matrices, and raw strings 
    into formatted LaTeX math blocks or inline delimiters for frontend display.
    """

    def __init__(self, display_mode: bool = True) -> None:
        """
        :param display_mode: If True, wraps LaTeX in '\\[' and '\\]' (block display).
                             If False, wraps in '$' and '$' (inline display).
        """
        self.display_mode = display_mode

    def _wrap(self, content: str) -> str:
        """Wraps LaTeX content in block or inline delimiters."""
        if not content or not content.strip():
            return ""
        if self.display_mode:
            return f"\\[{content.strip()}\\]"
        return f"${content.strip()}$"

    def inline(self, expr: Any) -> str:
        """
        Renders inline LaTeX math wrapped in single dollar signs ($ ... $).
        Prevents variables and micro-expressions from breaking into block elements.
        """
        if expr is None:
            return ""
        if isinstance(expr, str):
            clean_str = expr.strip()
            # Avoid double wrapping if already delimited
            if clean_str.startswith("$") and clean_str.endswith("$"):
                return clean_str
            return f"${clean_str}$"
        try:
            return f"${latex(expr)}$"
        except Exception as exc:
            logger.warning(f"Failed to render inline expression: {exc}")
            return f"${expr}$"

    def render(self, obj: Any) -> str:
        """
        Universal entry point. Converts any incoming mathematical 
        object or string to LaTeX using the default display mode.
        """
        if obj is None:
            return ""

        # SymPy Equation
        if isinstance(obj, Eq):
            return self.equation(obj)

        # Matrices (Dense/Sparse)
        if isinstance(obj, MatrixBase):
            return self.matrix(obj)

        # Standard SymPy Expressions
        if isinstance(obj, Basic):
            try:
                return self._wrap(latex(obj))
            except Exception as exc:
                logger.warning(f"Failed to render SymPy expression to LaTeX: {exc}")
                return str(obj)

        # Plain Strings
        if isinstance(obj, str):
            if "=" in obj:
                return self.equation(obj)
            return obj

        # General Fallback
        try:
            return self._wrap(latex(obj))
        except Exception:
            return str(obj)

    def equation(self, eq: Union[Eq, str]) -> str:
        """Renders an equation or equation string into LaTeX."""
        if isinstance(eq, str):
            if "=" in eq:
                # Limit split to 1 to prevent breaking multi-equality strings
                parts = eq.split("=", 1)
                left, right = parts[0].strip(), parts[1].strip()
                
                # Attempt parsing left and right sides via SymPy for cleaner LaTeX
                try:
                    left_tex = latex(sympify(left, evaluate=False))
                    right_tex = latex(sympify(right, evaluate=False))
                    return self._wrap(f"{left_tex} = {right_tex}")
                except Exception:
                    return self._wrap(f"{left} = {right}")
            return eq

        try:
            return self._wrap(latex(eq))
        except Exception as exc:
            logger.error(f"Error formatting SymPy Eq: {exc}")
            return str(eq)

    def fraction(self, numerator: Any, denominator: Any) -> str:
        """Formats a numerator and denominator as a LaTeX fraction."""
        try:
            num_tex = latex(numerator) if isinstance(numerator, Basic) else str(numerator)
            den_tex = latex(denominator) if isinstance(denominator, Basic) else str(denominator)
            return self._wrap(f"\\frac{{{num_tex}}}{{{den_tex}}}")
        except Exception as exc:
            logger.error(f"Error building LaTeX fraction: {exc}")
            return f"{numerator}/{denominator}"

    def matrix(self, mat: Union[MatrixBase, Any]) -> str:
        """Formats a SymPy matrix to a LaTeX bmatrix block."""
        try:
            return self._wrap(latex(mat))
        except Exception as exc:
            logger.error(f"Error building LaTeX matrix: {exc}")
            return str(mat)

    def answer(self, result: Any) -> str:
        """Formats the final output or solution block."""
        return self.render(result)


# Global Singleton Instance
latex_builder = LatexBuilder()