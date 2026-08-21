"""
Parser Result Model
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from sympy import Eq


@dataclass(frozen=True, slots=True)
class ParserResult:
    """
    Result returned by the mathematics parser.
    """

    expression: Any | None = None
    equation: Eq | None = None
    variable: Any | None = None