"""
========================================================
LOCAL LLM STUDIO - Exam OCR & Superscript Repair Module
Offline AI Workspace for Africa

Author: Habib Aliyu Yunus
Competition: Africa Deep Tech Laptop LLM Challenge 2026
Description: Context-aware pre-processor that detects and repairs 
             OCR superscript loss (e.g., '52 + 122' -> '5^2 + 12^2') 
             in WAEC/JAMB/NECO examination questions.
========================================================
"""

import re
import logging
from typing import Tuple, Dict, Optional, List

logger = logging.getLogger("LocalLLMStudio.ExamOCRCleaner")


class ExamOCRCleaner:
    """
    Intelligent pre-processor for repairing common PDF/OCR extraction errors
    found in African national exam past papers (WAEC, NECO, JAMB).
    """

    # Common exam base numbers frequently squared or cubed in questions
    COMMON_SQUARED_BASES = {
        "1", "2", "3", "4", "5", "6", "7", "8", "9",
        "10", "11", "12", "13", "14", "15", "16", "20", "25", "30"
    }

    @classmethod
    def repair_variable_exponents(cls, text: str) -> str:
        """
        Converts algebraic terms like 'x2', 'y3', 'a2' into 'x^2', 'y^3', 'a^2'.
        """
        return re.sub(r'\b([a-zA-Z])([2-4])\b', r'\1^\2', text)

    @classmethod
    def repair_spaced_ocr_exponents(cls, text: str) -> str:
        """
        Fixes PDF OCR spaces inserted before superscripts (e.g., '13 2 - 15 2' -> '13^2 - 15^2').
        """
        return re.sub(r'(\b\d+)\s+([234])\b', r'\1^\2', text)

    @classmethod
    def generate_candidate_repairs(cls, text: str) -> List[Tuple[str, str]]:
        """
        Generates potential candidate expressions by identifying suspicious 2-digit 
        and 3-digit numbers ending in 2 or 3 that match standard exam square/cube patterns.
        Supports 1-digit bases (52 -> 5^2, 62 -> 6^2) and 2-digit bases (122 -> 12^2, 152 -> 15^2).
        """
        candidates = []
        if not text:
            return candidates

        def replace_suspicious_powers(match: re.Match) -> str:
            full_num = match.group(0)
            prefix = full_num[:-1]
            suffix = full_num[-1]

            if prefix in cls.COMMON_SQUARED_BASES and suffix in ("2", "3"):
                return f"{prefix}^{suffix}"
            return full_num

        # Apply transformation if operators (+, -, *, /, =) or math contexts exist
        if re.search(r'[\+\-\*/=]', text):
            # Matches 2-digit (e.g. 52, 62) and 3-digit numbers (e.g. 122, 132, 152)
            repaired = re.sub(r'\b([1-9]\d?)[23]\b', replace_suspicious_powers, text)
            if repaired != text:
                candidates.append((
                    repaired,
                    "Detected potential OCR superscript loss in exam paper. "
                    "Converted collapsed digits (e.g., '52', '122') to powers ('5²', '12²')."
                ))

        return candidates

    @classmethod
    def preprocess(cls, raw_text: str) -> Tuple[str, Optional[str]]:
        """
        Primary entry point. Applies deterministic repairs (variable exponents & spaced OCR).
        Returns: (repaired_text, repair_note_if_any)
        """
        if not raw_text:
            return "", None

        working_text = raw_text.strip()
        repair_notes = []

        # 1. Repair spaced OCR exponents ('13 2' -> '13^2')
        spaced_repaired = cls.repair_spaced_ocr_exponents(working_text)
        if spaced_repaired != working_text:
            working_text = spaced_repaired
            repair_notes.append("Fixed OCR spacing between base and exponent.")

        # 2. Repair variable exponents ('x2' -> 'x^2')
        var_repaired = cls.repair_variable_exponents(working_text)
        if var_repaired != working_text:
            working_text = var_repaired
            repair_notes.append("Converted collapsed variable powers (e.g., 'x2' → 'x²').")

        note = " | ".join(repair_notes) if repair_notes else None
        return working_text, note