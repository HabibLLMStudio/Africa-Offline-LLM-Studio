"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Parser

Author:
Habib Aliyu Yunus

Purpose
-------
Centralized parser and normalizer for mathematical input.

Responsibilities
----------------
- Normalize mathematical notation.
- Support ^ as exponentiation.
- Support implicit multiplication.
- Normalize Unicode mathematical operators.
- Parse mathematical expressions using SymPy.
- Detect variables.
- Parse expressions consistently across all solvers.

All mathematical solvers should use this parser instead
of calling SymPy parse_expr() directly.
=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

import sympy as sp
from sympy.core.expr import Expr
from sympy.core.symbol import Symbol
from sympy.parsing.sympy_parser import (
    convert_xor,
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)


@dataclass(frozen=True, slots=True)
class MathParserConfig:
    """
    Configuration for the mathematics parser.
    """

    normalize_unicode: bool = True
    enable_implicit_multiplication: bool = True
    allow_equations: bool = True

    transformations: tuple[Any, ...] = field(
        default_factory=lambda: (
            *standard_transformations,
            convert_xor,
            implicit_multiplication_application,
        )
    )


class MathParser:
    """
    Professional centralized mathematics parser.
    """

    def __init__(
        self,
        config: MathParserConfig | None = None,
    ) -> None:
        self.config = config or MathParserConfig()

    # --------------------------------------------------
    # Cleaning
    # --------------------------------------------------

    def clean(self, expression: str) -> str:
        """
        Normalize mathematical notation before parsing.
        """

        if not isinstance(expression, str):
            raise TypeError(
                "Mathematical expression must be a string."
            )

        expression = expression.strip()

        if not expression:
            raise ValueError(
                "Mathematical expression cannot be empty."
            )

        if not self.config.normalize_unicode:
            return expression

        replacements = {
            "×": "*",
            "÷": "/",
            "−": "-",
            "–": "-",
            "—": "-",
            "π": "pi",
            "∞": "oo",
            "√": "sqrt",
            "²": "^2",
            "³": "^3",
        }

        for old, new in replacements.items():
            expression = expression.replace(old, new)

        return expression

    # --------------------------------------------------
    # Parsing
    # --------------------------------------------------

    def parse(self, expression: str) -> Expr:
        """
        Parse a mathematical expression into a SymPy object.
        """

        cleaned = self.clean(expression)

        try:
            return parse_expr(
                cleaned,
                transformations=self.config.transformations,
            )

        except Exception as exc:
            raise ValueError(
                f"Unable to parse mathematical expression: "
                f"{expression!r}"
            ) from exc

    # --------------------------------------------------
    # Variable Detection
    # --------------------------------------------------

    def detect_variables(
        self,
        expression: Expr,
    ) -> tuple[Symbol, ...]:
        """
        Return symbols appearing in an expression.
        """

        if not isinstance(expression, Expr):
            raise TypeError(
                "expression must be a SymPy expression."
            )

        return tuple(
            sorted(
                expression.free_symbols,
                key=lambda symbol: symbol.name,
            )
        )

    def detect_variable(
        self,
        expression: Expr,
        preferred: str = "x",
    ) -> Symbol:
        """
        Detect the primary variable.

        Preference is given to x when present.
        """

        variables = self.detect_variables(expression)

        if not variables:
            return sp.Symbol(preferred)

        for variable in variables:
            if variable.name == preferred:
                return variable

        if len(variables) == 1:
            return variables[0]

        return variables[0]


math_parser = MathParser()


__all__ = [
    "MathParser",
    "MathParserConfig",
    "math_parser",
]