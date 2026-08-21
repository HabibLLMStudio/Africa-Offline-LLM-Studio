"""
============================================================
Africa Offline LLM Studio
Professional Programming Language Detector
============================================================

Module:
    backend/programming/language_detector.py

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Purpose:
    Detect the most likely programming language involved in
    a user's programming request or source-code snippet.

Supported Languages:
    1. Python
    2. JavaScript
    3. Java
    4. C++
    5. PHP
    6. HTML
    7. CSS
    8. SQL

Design Principles:
    - Deterministic detection.
    - Offline operation.
    - Pre-compiled regex for maximum performance.
    - Weighted pattern scoring (Strong vs. Weak keywords).
    - Precise regex matching without false positives.
    - Safe handling of empty and invalid input.
============================================================
"""

from __future__ import annotations

import logging
import re
from typing import Dict, List, Optional, Tuple, Pattern


# ============================================================
# LOGGER
# ============================================================

logger = logging.getLogger("LocalLLMStudio.ProgrammingLanguageDetector")


# ============================================================
# PROGRAMMING LANGUAGE DETECTOR
# ============================================================

class ProgrammingLanguageDetector:
    """
    Detect the most likely programming language from text.

    Supports both natural-language programming requests and source-code snippets.
    Detection is deterministic, pre-compiled for performance, and offline.
    """

    LANGUAGES: Tuple[str, ...] = (
        "python",
        "javascript",
        "java",
        "cpp",
        "php",
        "html",
        "css",
        "sql",
    )

    # --------------------------------------------------------
    # Strong Explicit Keyword Patterns (Full Weight)
    # --------------------------------------------------------
    _EXPLICIT_STRONG_PATTERNS_RAW: Dict[str, Tuple[str, ...]] = {
        "python": (
            r"\bpython\b",
            r"\bpython\s*3\b",
        ),
        "javascript": (
            r"\bjavascript\b",
            r"\bjavascript\s*es\d*\b",
            r"\bnode\.js\b",
            r"\bnodejs\b",
        ),
        "java": (
            r"\bjava\b",
        ),
        "cpp": (
            r"(?<!\w)c\+\+(?!\w)",  # Lookaround for boundary safety
            r"\bcpp\b",
            r"\bc\s+plus\s+plus\b",
        ),
        "php": (
            r"\bphp\b",
        ),
        "html": (
            r"\bhtml\b",
            r"\bhtml5\b",
        ),
        "css": (
            r"\bcss\b",
            r"\bcss3\b",
        ),
        "sql": (
            r"\bsql\b",
            r"\bmysql\b",
            r"\bpostgresql\b",
            r"\bpostgres\b",
            r"\bsqlite\b",
        ),
    }

    # --------------------------------------------------------
    # Weak Explicit Keyword / Abbreviation / Framework Patterns
    # --------------------------------------------------------
    _EXPLICIT_WEAK_PATTERNS_RAW: Dict[str, Tuple[str, ...]] = {
        "python": (
            r"\bpy\b",
        ),
        "javascript": (
            r"\bjs\b",
            r"\breact\b",
            r"\bvue\b",
            r"\bexpress\.js\b",
        ),
        "java": (),
        "cpp": (),
        "php": (
            r"\blaravel\b",
            r"\bsymfony\b",  # Corrected spelling
        ),
        "html": (),
        "css": (),
        "sql": (),
    }

    # --------------------------------------------------------
    # Strong Code Signature Patterns
    # --------------------------------------------------------
    _SIGNATURE_PATTERNS_RAW: Dict[str, Tuple[str, ...]] = {
        "python": (
            r"\bdef\s+[A-Za-z_]\w*\s*\(",
            r"\bfrom\s+[A-Za-z_][\w.]*\s+import\b",
            r"\bimport\s+[A-Za-z_]\w*",
            r"\bprint\s*\(",
            r"\bfor\s+\w+\s+in\s+",
            r"\bif\s+__name__\s*==\s*['\"]__main__['\"]",
            r"\bdef\s+__init__\s*\(",
            r"\bself\.[A-Za-z_]\w*",
            r"\bclass\s+\w+\s*(?:\([^)]*\))?\s*:",
            r"\belif\b",
        ),
        "javascript": (
            r"\bconst\s+[A-Za-z_$]\w*",
            r"\blet\s+[A-Za-z_$]\w*",
            r"\bvar\s+[A-Za-z_$]\w*",
            r"\bconsole\.log\s*\(",
            r"\bdocument\.(?:getElementById|querySelector|querySelectorAll)\s*\(",
            r"\bfunction\s+\w*\s*\(",
            r"\basync\s+function\b",
            r"\bawait\s+",
            r"(?:\([^\)]*\)|\b\w+)\s*=>\s*\{?",
        ),
        "java": (
            r"\bpublic\s+class\s+\w+",
            r"\bprivate\s+(?:static\s+)?\w+",
            r"\bprotected\s+(?:static\s+)?\w+",
            r"\bpublic\s+static\s+void\s+main\s*\(",
            r"\bSystem\.out\.print(?:ln)?\s*\(",
            r"\bnew\s+[A-Z]\w*\s*\(",
            r"\bextends\s+[A-Z]\w*",
            r"\bimplements\s+[A-Z]\w*",
        ),
        "cpp": (
            r"#\s*include\s*<[a-zA-Z0-9_]+>",
            r"\bstd::",
            r"\bcout\s*<<",
            r"\bcin\s*>>",
            r"\busing\s+namespace\s+std\b",
            r"\bnullptr\b",
            r"\bint\s+main\s*\([^)]*\)\s*\{",
        ),
        "php": (
            r"<\?php\b",
            r"<\?=",
            r"\$\w+\s*=",
            r"\becho\s+",
            r"\bmysqli_\w+\s*\(",
            r"\bPDO\s*\(",
            r"\bfunction\s+\w+\s*\([^)]*\)\s*:\s*\w+\s*\{",
        ),
        "html": (
            r"<!DOCTYPE\s+html",
            r"<html\b[^>]*>",
            r"<head\b[^>]*>",
            r"<body\b[^>]*>",
            r"<div\b[^>]*>",
            r"<span\b[^>]*>",
            r"<p\b[^>]*>",
            r"<h[1-6]\b[^>]*>",
            r"<form\b[^>]*>",
            r"<input\b[^>]*>",
        ),
        "css": (
            r"\bcolor\s*:\s*[^;]+;",
            r"\bbackground(?:-color)?\s*:\s*[^;]+;",
            r"\bfont-(?:size|family)\s*:\s*[^;]+;",
            r"\bmargin(?:-(?:top|right|bottom|left))?\s*:\s*[^;]+;",
            r"\bpadding(?:-(?:top|right|bottom|left))?\s*:\s*[^;]+;",
            r"\bdisplay\s*:\s*[^;]+;",
            r"#[A-Fa-f0-9]{3,8}\b",
            r"\.[A-Za-z_-][\w-]*\s*\{",
        ),
        "sql": (
            r"\bSELECT\b[\s\S]*?\bFROM\b",
            r"\bINSERT\s+INTO\b",
            r"\bUPDATE\b[\s\S]*?\bSET\b",
            r"\bDELETE\s+FROM\b",
            r"\bCREATE\s+(?:TABLE|DATABASE|INDEX|VIEW)\b",
            r"\bALTER\s+TABLE\b",
            r"\bDROP\s+TABLE\b",
            r"\bJOIN\b",
            r"\bWHERE\b",
            r"\bGROUP\s+BY\b",
            r"\bORDER\s+BY\b",
        ),
    }

    # --------------------------------------------------------
    # Score Configuration
    # --------------------------------------------------------
    EXPLICIT_KEYWORD_SCORE: int = 6
    EXPLICIT_WEAK_SCORE: int = 3
    SIGNATURE_SCORE: int = 3
    MINIMUM_SCORE: int = 2

    def __init__(self) -> None:
        """
        Initialize detector by pre-compiling all regex patterns.
        """
        self.explicit_strong: Dict[str, List[Pattern[str]]] = {
            lang: [re.compile(p, re.IGNORECASE) for p in patterns]
            for lang, patterns in self._EXPLICIT_STRONG_PATTERNS_RAW.items()
        }

        self.explicit_weak: Dict[str, List[Pattern[str]]] = {
            lang: [re.compile(p, re.IGNORECASE) for p in patterns]
            for lang, patterns in self._EXPLICIT_WEAK_PATTERNS_RAW.items()
        }

        self.signatures: Dict[str, List[Pattern[str]]] = {
            lang: [re.compile(p, re.IGNORECASE | re.MULTILINE) for p in patterns]
            for lang, patterns in self._SIGNATURE_PATTERNS_RAW.items()
        }

    # ========================================================
    # PUBLIC DETECTOR
    # ========================================================

    def detect(self, text: Optional[str]) -> Dict[str, object]:
        """
        Detect the most likely programming language from input text.
        """
        if text is None:
            return self._empty_result()

        try:
            normalized_text = self._normalize(str(text))
        except Exception as exc:
            logger.warning("Unable to normalize detector input: %s", exc)
            return self._empty_result()

        if not normalized_text:
            return self._empty_result()

        logger.debug("Processing language detection input.")

        scores: Dict[str, int] = {lang: 0 for lang in self.LANGUAGES}
        evidence: Dict[str, List[str]] = {lang: [] for lang in self.LANGUAGES}

        # Step 1: Explicit keyword scoring (Strong vs. Weak)
        self._score_explicit_keywords(normalized_text, scores, evidence)

        # Step 2: Source-code signature scoring
        self._score_signatures(normalized_text, scores, evidence)

        # Step 3: Best language evaluation
        best_language = self._get_best_language(scores)

        if best_language is None or scores[best_language] < self.MINIMUM_SCORE:
            return {
                "language": None,
                "confidence": 0.0,
                "method": "unknown",
                "scores": scores,
                "evidence": evidence,
            }

        confidence = self._calculate_normalized_confidence(scores, best_language)
        method = self._determine_method(best_language, evidence)

        return {
            "language": best_language,
            "confidence": round(confidence, 3),
            "method": method,
            "scores": scores,
            "evidence": evidence,
        }

    # ========================================================
    # INTERNAL METHODS
    # ========================================================

    @staticmethod
    def _normalize(text: str) -> str:
        """
        Normalize whitespace without altering source-code meaning.
        """
        text = text.replace("\r\n", "\n").replace("\r", "\n")
        text = re.sub(r"[ \t]+", " ", text)
        return text.strip()

    def _score_explicit_keywords(
        self,
        text: str,
        scores: Dict[str, int],
        evidence: Dict[str, List[str]],
    ) -> None:
        # Score strong keywords
        for language, patterns in self.explicit_strong.items():
            for pattern in patterns:
                match = pattern.search(text)
                if match:
                    scores[language] += self.EXPLICIT_KEYWORD_SCORE
                    evidence[language].append(f"explicit_strong:{match.group(0)}")

        # Score weak keywords / abbreviations
        for language, patterns in self.explicit_weak.items():
            for pattern in patterns:
                match = pattern.search(text)
                if match:
                    scores[language] += self.EXPLICIT_WEAK_SCORE
                    evidence[language].append(f"explicit_weak:{match.group(0)}")

    def _score_signatures(
        self,
        text: str,
        scores: Dict[str, int],
        evidence: Dict[str, List[str]],
    ) -> None:
        for language, patterns in self.signatures.items():
            for pattern in patterns:
                match = pattern.search(text)
                if match:
                    scores[language] += self.SIGNATURE_SCORE
                    evidence[language].append(f"signature:{match.group(0)}")

    def _get_best_language(self, scores: Dict[str, int]) -> Optional[str]:
        if not scores:
            return None
        best_lang = max(scores, key=scores.get)
        return best_lang if scores[best_lang] > 0 else None

    @staticmethod
    def _calculate_normalized_confidence(
        scores: Dict[str, int],
        best_language: str,
    ) -> float:
        """
        Calculates a heuristic score ratio (0.0 to 1.0).
        Serves as a deterministic measure of dominance among detected signals.
        """
        total_score = sum(scores.values())
        if total_score <= 0:
            return 0.0
        return max(0.0, min(1.0, scores[best_language] / total_score))

    @staticmethod
    def _determine_method(best_language: str, evidence: Dict[str, List[str]]) -> str:
        lang_evidence = evidence.get(best_language, [])
        has_explicit = any("explicit" in item for item in lang_evidence)
        has_signature = any(item.startswith("signature:") for item in lang_evidence)

        if has_explicit and has_signature:
            return "explicit_and_signature"
        if has_explicit:
            return "explicit_keyword"
        if has_signature:
            return "signature_analysis"
        return "unknown"

    def _empty_result(self) -> Dict[str, object]:
        return {
            "language": None,
            "confidence": 0.0,
            "method": "empty",
            "scores": {lang: 0 for lang in self.LANGUAGES},
            "evidence": {lang: [] for lang in self.LANGUAGES},
        }


# Singleton instance
language_detector = ProgrammingLanguageDetector()


def detect_language(text: Optional[str]) -> Dict[str, object]:
    """
    Convenience function for programming-language detection.
    """
    return language_detector.detect(text)


# ============================================================
# DIRECT MODULE TEST
# ============================================================

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)

    tests = [
        "Write a C++ program to sort numbers",
        "Write a Symfony backend endpoint in PHP",
        "SELECT id, name\nFROM users\nWHERE status = 'active';",
        "const total = price * quantity; console.log(total);",
        "The database query returned null",
        "I need help with programming",
        "",
    ]

    print("\n" + "=" * 60)
    print("FINAL PROGRAMMING LANGUAGE DETECTOR BENCHMARK")
    print("=" * 60)

    for test_input in tests:
        res = detect_language(test_input)
        print(f"\nInput: {repr(test_input)}")
        print(f"Result: {res['language']} | Confidence: {res['confidence']} | Method: {res['method']}")
        print(f"Evidence: {res['evidence'].get(res['language'], []) if res['language'] else 'None'}")