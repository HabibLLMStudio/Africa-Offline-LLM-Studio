"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Theme

Author   : Habib Aliyu Yunus
Version  : 2.0.0
License  : MIT

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Provides a centralized and immutable theme configuration
for the Africa Offline LLM Studio Mathematics Engine.

Features
--------
✓ Consistent section labels
✓ Unicode icons
✓ Decorative separators
✓ Immutable configuration
✓ Type hinted
✓ PEP 8 compliant
✓ Easily customizable
✓ Production ready

=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class MathTheme:
    """
    Immutable theme configuration used throughout the
    mathematics engine.

    This class centralizes all section titles and
    decorative elements to ensure consistent formatting.
    """

    # --------------------------------------------------
    # Section Titles
    # --------------------------------------------------

    solution: str = "📘 Solution"
    question: str = "📘 Question"
    objective: str = "🎯 Objective"
    topic: str = "📖 Topic"
    difficulty: str = "📊 Difficulty"

    step: str = "📝 Step"
    explanation: str = "💡 Explanation"
    formula: str = "📐 Formula"
    theorem: str = "📚 Theorem"
    definition: str = "📖 Definition"
    proof: str = "✔ Proof"

    answer: str = "✅ Final Answer"
    verification: str = "✔ Verification"
    summary: str = "📋 Summary"

    note: str = "📝 Note"
    hint: str = "💡 Hint"
    warning: str = "⚠ Common Mistake"
    exam_tip: str = "🎓 WAEC / NECO / JAMB Tip"

    success: str = "✅ Success"
    failure: str = "❌ Error"

    # --------------------------------------------------
    # Decorative Elements
    # --------------------------------------------------

    line: str = "─" * 60
    heavy_line: str = "═" * 60
    dotted_line: str = "·" * 60

    bullet: str = "•"
    arrow: str = "➜"
    check: str = "✓"
    cross: str = "✗"

    # --------------------------------------------------
    # Formatting Helpers
    # --------------------------------------------------

    def header(self, title: str) -> str:
        """
        Create a formatted section header.
        """
        return f"{title}\n{self.line}"

    def boxed_header(self, title: str) -> str:
        """
        Create a boxed section header.
        """
        return (
            f"{self.heavy_line}\n"
            f"{title}\n"
            f"{self.heavy_line}"
        )

    def separator(self) -> str:
        """
        Return a standard separator line.
        """
        return self.line

    def strong_separator(self) -> str:
        """
        Return a heavy separator line.
        """
        return self.heavy_line

    def divider(self) -> str:
        """
        Return a dotted divider.
        """
        return self.dotted_line

    def bullet_item(self, text: str) -> str:
        """
        Format a bulleted item.
        """
        return f"{self.bullet} {text}"

    def numbered_step(self, number: int, text: str) -> str:
        """
        Format a numbered solution step.
        """
        return f"{self.step} {number}: {text}"

    def success_message(self, text: str) -> str:
        """
        Format a success message.
        """
        return f"{self.success} {text}"

    def error_message(self, text: str) -> str:
        """
        Format an error message.
        """
        return f"{self.failure} {text}"


# Singleton instance
theme = MathTheme()