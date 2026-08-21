"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Input Cleaner

Author   : Habib Aliyu Yunus
Version  : 3.0.0
License  : MIT

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized input cleaner for mathematical expressions.

Responsibilities
----------------
• Normalize Unicode symbols
• Remove unnecessary whitespace
• Standardize operators
• Prepare expressions for parsing
• Keep parser logic clean

=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from math_engine.utils.cleaner import cleaner


@dataclass(frozen=True, slots=True)
class CleanerConfig:
    """
    Configuration for mathematical input cleaning.
    """

    normalize_unicode: bool = True

    normalize_spaces: bool = True

    normalize_exponents: bool = True

    normalize_constants: bool = True


class MathCleaner:
    """
    Professional mathematics input cleaner.
    """

    def __init__(
        self,
        config: CleanerConfig | None = None,
    ) -> None:

        self.config = config or CleanerConfig()

      # --------------------------------------------------
    # Public API
    # --------------------------------------------------

    def clean(self, text: str) -> str:
        """
        Clean and normalize mathematical input.
        """

        if not isinstance(text, str):
            raise TypeError(
                "Input must be a string."
            )

        text = text.strip()

        if self.config.normalize_spaces:
            text = self._normalize_spaces(text)

        if self.config.normalize_unicode:
            text = self._normalize_unicode(text)

        if self.config.normalize_exponents:
            text = self._normalize_exponents(text)

        if self.config.normalize_constants:
            text = self._normalize_constants(text)

        return text
    # --------------------------------------------------
    # Helpers
    # --------------------------------------------------

    @staticmethod
    def _normalize_spaces(text: str) -> str:
        """
        Remove unnecessary whitespace.
        """
        return " ".join(text.split())

    @staticmethod
    def _normalize_unicode(text: str) -> str:
        """
        Normalize Unicode mathematical symbols.
        """

        replacements = {

            "×": "*",
            "÷": "/",

            "−": "-",
            "–": "-",

            "≤": "<=",
            "≥": ">=",
            "≠": "!=",

            "√": "sqrt",

            "^": "**",
        }

        for old, new in replacements.items():
            text = text.replace(old, new)

        return text

    @staticmethod
    def _normalize_exponents(text: str) -> str:
        """
        Convert superscript digits into powers.
        """

        superscripts = {

            "²": "**2",
            "³": "**3",
            "⁴": "**4",
            "⁵": "**5",
            "⁶": "**6",
            "⁷": "**7",
            "⁸": "**8",
            "⁹": "**9",
            "⁰": "**0",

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


# Singleton instance
cleaner = MathCleaner()