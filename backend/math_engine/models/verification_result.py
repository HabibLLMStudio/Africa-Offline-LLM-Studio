"""
=========================================================
Africa Offline LLM Studio
Verification Result Model

Author   : Habib Aliyu Yunus
Version  : 3.0.0
License  : MIT

Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class VerificationResult:
    """
    Represents the outcome of a mathematical verification.

    Attributes
    ----------
    passed : bool
        Indicates whether the verification succeeded.

    message : str
        Human-readable verification status.

    details : str
        Additional information about the verification.
    """

    passed: bool
    message: str
    details: str = ""

    def __bool__(self) -> bool:
        """
        Allow direct boolean evaluation.

        Example
        -------
        if result:
            ...
        """
        return self.passed