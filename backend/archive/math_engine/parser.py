"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Parser

Author   : Habib Aliyu Yunus
Version  : 3.0.0
License  : MIT

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized mathematical parser for the Africa Offline
LLM Studio.

Responsibilities
----------------
• Parse mathematical expressions
• Parse equations
• Detect variables
• Normalize mathematical input
• Support implicit multiplication
• Provide a single parsing interface for every solver

Notes
-----
All mathematical solvers should use this parser instead
of calling SymPy's parse_expr() directly.

=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from sympy import Eq
from sympy.core.symbol import Symbol
from sympy.parsing.sympy_parser import (
    implicit_multiplication_application,
    parse_expr,
    standard_transformations,
)

from math_engine.models.parser_result import ParserResult


@dataclass(frozen=True, slots=True)
class MathParserConfig:
    """
    Configuration options for the mathematics parser.
    """

    enable_implicit_multiplication: bool = True

    normalize_unicode: bool = True

    allow_equations: bool = True

    transformations: tuple = field(
        default_factory=lambda: (
            standard_transformations
            + (implicit_multiplication_application,)
        )
    )


class MathParser:
    """
    Professional mathematics parser.

    This class is responsible for converting user input
    into SymPy objects.

    Every mathematical solver should use this parser.
    """

    def __init__(
        self,
        config: MathParserConfig | None = None,
    ) -> None:

        self.config = config or MathParserConfig()

    # --------------------------------------------------
    # Input Cleaning
    # --------------------------------------------------

    def clean(self, expression: str) -> str:
        """
        Normalize user input before parsing.

        Examples
        --------
        2x+5     -> 2x+5
        x^2      -> x**2
        5×4      -> 5*4
        9÷3      -> 9/3
        π        -> pi
        −        -> -
        """

        expression = expression.strip()

        if not self.config.normalize_unicode:
            return expression

        replacements = {
            "^": "**",
            "×": "*",
            "÷": "/",
            "−": "-",
            "–": "-",
            "π": "pi",
            "√": "sqrt",
        }

        for old, new in replacements.items():
            expression = expression.replace(old, new)

        return expression

    # --------------------------------------------------
    # Helpers
    # --------------------------------------------------

    def _parse(self, expression: str):
        """
        Internal SymPy parser.

        This method should not be used directly outside
        this class.
        """

        return parse_expr(
            expression,
            transformations=self.config.transformations,
        )

    @staticmethod
    def detect_variable(expression: Any) -> Symbol:
        """
        Detect the variable used in a SymPy expression.

        Raises
        ------
        ValueError
            If no variable exists or multiple variables
            are found.
        """

        symbols = sorted(
            expression.free_symbols,
            key=lambda symbol: symbol.name,
        )

        if not symbols:
            raise ValueError(
                "No variable found."
            )

        if len(symbols) > 1:
            raise ValueError(
                "Only single-variable expressions "
                "are currently supported."
            )

        return symbols[0]