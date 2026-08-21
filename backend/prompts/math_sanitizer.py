"""
========================================================
LOCAL LLM STUDIO - Math Post-Processing Sanitizer
Offline AI Workspace for Africa

Author: Habib Aliyu Yunus
File: math_sanitizer.py
Description: Regex post-processor to convert raw unit 
             exponents into valid LaTeX expressions.
========================================================
"""

import re

UNITS_REGEX = r"(cm|mm|km|m|ft|in|dm)"

def sanitize_unit_exponents(text: str) -> str:
    """
    Cleans up raw LLM text outputs by converting unescaped unit exponents 
    into standardized LaTeX formatting.
    """
    if not text:
        return ""

    # 1. Convert attached or adjacent numbers with raw units (e.g., "113.04cm3" -> "113.04 \text{cm}^3")
    text = re.sub(
        rf"(\d+(?:\.\d+)?)\s*{UNITS_REGEX}([234])\b",
        r"\1 \\text{\2}^\3",
        text
    )

    # 2. Fix raw unit carets missing \text{} wrapper (e.g., "cm^3" -> "\text{cm}^3")
    text = re.sub(
        rf"(?<!\\text\{{)\b{UNITS_REGEX}\^([234])\b",
        r"\\text{\1}^\2",
        text
    )

    # 3. Fix standalone raw units with exponent numbers (e.g., "cm3" -> "\text{cm}^3")
    text = re.sub(
        rf"(?<!\\text\{{)\b{UNITS_REGEX}([234])\b",
        r"\\text{\1}^\2",
        text
    )

    return text