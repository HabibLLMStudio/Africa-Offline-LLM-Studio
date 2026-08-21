"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Input Cleaner

Author   : Habib Aliyu Yunus
Version  : 3.1.0
License  : MIT

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized input cleaner for mathematical expressions.

Responsibilities
----------------
• Normalize Unicode symbols
• Remove unnecessary whitespace
• Standardize mathematical operators
• Normalize mathematical constants
• Normalize superscripts
• Prepare expressions for symbolic parsing
• Keep parser logic clean

This module performs ONLY text normalization.
It does not parse, solve, or verify mathematics.

=========================================================
"""

from __future__ import annotations

import re
from dataclasses import dataclass


# =========================================================
# Configuration
# =========================================================

@dataclass(frozen=True, slots=True)
class CleanerConfig:
    """
    Configuration options for mathematical input cleaning.
    """

    normalize_spaces: bool = True
    normalize_unicode: bool = True
    normalize_exponents: bool = True
    normalize_constants: bool = True
    lowercase_functions: bool = True


# =========================================================
# Cleaner
# =========================================================

class MathCleaner:
    """
    Professional mathematics input cleaner.

    Every mathematical expression should pass through
    this class before reaching the parser.

    Examples
    --------
    2x² + 5
        -> 2x**2 + 5

    5 × 8
        -> 5 * 8

    8 ÷ 2
        -> 8 / 2

    πr²
        -> pir**2

    √16
        -> sqrt16

    x ^ 2
        -> x ** 2
    """

    def __init__(
        self,
        config: CleanerConfig | None = None,
    ) -> None:

        self.config = config or CleanerConfig()

    # -----------------------------------------------------
    # Public API
    # -----------------------------------------------------

    def clean(self, text: str) -> str:
        """
        Clean and normalize mathematical text.

        Parameters
        ----------
        text : str

        Returns
        -------
        str
            Normalized expression.
        """

        if not isinstance(text, str):
            raise TypeError(
                "Input must be a string."
            )

        text = text.strip()

        if not text:
            raise ValueError(
                "Input cannot be empty."
            )

        if self.config.normalize_spaces:
            text = self._normalize_spaces(text)

        if self.config.normalize_unicode:
            text = self._normalize_unicode(text)

        if self.config.normalize_exponents:
            text = self._normalize_exponents(text)

        if self.config.normalize_constants:
            text = self._normalize_constants(text)

        if self.config.lowercase_functions:
            text = self._normalize_functions(text)

        return text

    # -----------------------------------------------------
    # Internal Helpers
    # -----------------------------------------------------

    @staticmethod
    def _normalize_spaces(text: str) -> str:
        """
        Collapse multiple spaces into one.
        """
        return re.sub(r"\s+", " ", text).strip()

    @staticmethod
    def _normalize_unicode(text: str) -> str:
        """
        Replace Unicode mathematical symbols.
        """

        replacements = {

            "×": "*",
            "÷": "/",

            "−": "-",
            "–": "-",
            "—": "-",

            "^": "**",

            "≤": "<=",
            "≥": ">=",
            "≠": "!=",

            "√": "sqrt",

        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def _normalize_exponents(text: str) -> str:
        """
        Convert Unicode superscripts into Python powers.
        """

        superscripts = {

            "⁰": "**0",
            "¹": "**1",
            "²": "**2",
            "³": "**3",
            "⁴": "**4",
            "⁵": "**5",
            "⁶": "**6",
            "⁷": "**7",
            "⁸": "**8",
            "⁹": "**9",

        }

        for old, new in superscripts.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def _normalize_constants(text: str) -> str:
        """
        Normalize mathematical constants.
        """

        replacements = {

            "π": "pi",
            "ℯ": "E",

        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def _normalize_functions(text: str) -> str:
        """
        Normalize common mathematical function names.
        """

        functions = [

            "Sin",
            "Cos",
            "Tan",
            "Log",
            "Ln",
            "Sqrt",

        ]

        for function in functions:
            text = text.replace(
                function,
                function.lower(),
            )

        return text


# =========================================================
# Singleton
# =========================================================

cleaner = MathCleaner()