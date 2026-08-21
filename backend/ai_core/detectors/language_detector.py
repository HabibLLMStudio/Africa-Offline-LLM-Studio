"""
=========================================================
Africa Offline AI Studio

Language Detector

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Multi-layered, lightweight language detection engine tailored 
for African and global languages (English, Hausa, Yoruba, Igbo, 
Nigerian Pidgin, Swahili, French, Arabic).

Combines Explicit Directives, Unicode Script Blocks, Diacritics,
and Keyword Frequency Scoring without external dependencies.
=========================================================
"""

import logging
import re
import unicodedata
from typing import Dict, List, Optional, Tuple

logger = logging.getLogger(__name__)


class LanguageDetector:
    """
    High-performance offline language detector supporting African and standard languages.
    """

    SUPPORTED_LANGUAGES = [
        "english",
        "hausa",
        "yoruba",
        "igbo",
        "pidgin",
        "swahili",
        "french",
        "arabic",
    ]

    def __init__(self):
        # Layer 1: Explicit instruction patterns ("Answer in Hausa", "In French", etc.)
        self.explicit_patterns: Dict[str, List[str]] = {
            "hausa": [r"\b(?:in|ga|matsayin)\s+hausa\b", r"\bhausa\b"],
            "yoruba": [r"\b(?:in|si)\s+yoruba\b", r"\byoruba\b"],
            "igbo": [r"\b(?:in|na)\s+igbo\b", r"\bigbo\b"],
            "pidgin": [r"\b(?:in|for)\s+pidgin\b", r"\bpidgin\b"],
            "swahili": [r"\b(?:in|kwa)\s+swahili\b", r"\bkiswahili\b", r"\bswahili\b"],
            "french": [r"\b(?:in|en)\s+french\b", r"\ben\s+français\b", r"\bfrench\b", r"\bfrançais\b"],
            "arabic": [r"\b(?:in|by)\s+arabic\b", r"\bبالعربية\b", r"\barabic\b"],
            "english": [r"\b(?:in|en)\s+english\b", r"\benglish\b"],
        }

        # Layer 2: Core Vocabulary & Keywords
        self.keywords: Dict[str, List[str]] = {
            "english": [
                "what", "how", "find", "solve", "calculate", "differentiate",
                "integrate", "explain", "describe", "show", "evaluate", "simplify",
            ],
            "hausa": [
                "menene", "yaya", "warware", "lissafi", "nuna", "sanar",
                "yadda", "mene", "shin", "fada", "faɗa", "tauraro",
            ],
            "yoruba": [
                "kini", "bawo", "ṣe", "iṣiro", "wa", "so", "sọ",
                "alaye", "tumọ", "nipasẹ", "jiṣẹ", "mọ",
            ],
            "igbo": [
                "gịnị", "kedu", "dozie", "gụpụta", "kọwaa", "chọta",
                "pụta", "bụ", "ndị", "nwere", "dịka",
            ],
            "pidgin": [
                "abeg", "wetin", "dey", "how", "na", "fit",
                "shey", "tiam", "sabi", "unawor", "pikin",
            ],
            "swahili": [
                "hesabu", "tafadhali", "onyesha", "suluhisha", "je", "nini",
                "vipi", "eleza", "pata", "kama", "sababu",
            ],
            "french": [
                "bonjour", "calculer", "résoudre", "trouver", "comment", "pourquoi",
                "expliquer", "déterminer", "simplifier", "quelle", "quel",
            ],
            "arabic": [
                "احسب", "حل", "كيف", "ما", "ماذا", "لماذا",
                "جد", "بسط", "اشتق", "تكامل", "اوجد", "أوجد",
            ],
        }

        # Layer 3: Unicode Script & Diacritic Markers
        self.unicode_ranges = {
            # Arabic script blocks (Standard + Extended + Presentation Forms)
            "arabic": re.compile(
                r"[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]"
            )
        }

        self.language_diacritics: Dict[str, List[str]] = {
            "yoruba": ["ṣ", "ẹ", "ọ", "gb"],
            "igbo": ["ị", "ụ", "ṅ", "gb"],
            "hausa": ["ɓ", "ɗ", "ƙ", "ƴ"],
            "french": ["é", "è", "à", "ç", "ê", "ù", "œ", "â", "î", "ô"],
        }

        logger.info("LanguageDetector initialized successfully with multi-layered detection strategy.")

    def detect(self, text: str) -> str:
        """
        Main entry point for language detection.

        Parameters
        ----------
        text : str
            Raw user input string.

        Returns
        -------
        str
            Detected language code string (e.g., 'hausa', 'yoruba', 'english').
        """
        if not text or not text.strip():
            return "english"

        cleaned_text = self._normalize_text(text)

        # 1. Layer 1: Check Explicit Request Directives (e.g., "in Hausa", "Solve ... in French")
        explicit_lang = self._detect_explicit_instruction(text)
        if explicit_lang:
            logger.debug(f"Language explicit directive matched: {explicit_lang}")
            return explicit_lang

        # 2. Layer 3: Unicode Script Range Detection (Instant lookup for Non-Latin scripts like Arabic)
        unicode_lang = self._detect_unicode_script(text)
        if unicode_lang:
            logger.debug(f"Language matched via Unicode script range: {unicode_lang}")
            return unicode_lang

        # 3. Layer 3 (Sub-check): Language-specific Diacritics & Hooked Letters
        diacritic_lang = self._detect_diacritics(cleaned_text)
        if diacritic_lang:
            logger.debug(f"Language matched via diacritic signature: {diacritic_lang}")
            return diacritic_lang

        # 4. Layer 2: Frequency Keyword Matching & Scoring
        keyword_lang = self._detect_by_keywords(cleaned_text)
        if keyword_lang:
            logger.debug(f"Language matched via keyword scoring: {keyword_lang}")
            return keyword_lang

        # 5. Default Fallback
        logger.debug("No high-confidence match found. Falling back to default: 'english'")
        return "english"

    def _normalize_text(self, text: str) -> str:
        """Lowercases and cleans input while preserving language-specific diacritics."""
        text = text.lower().strip()
        # Ensure NFC normalization so characters like 'e' + accent remain single combined glyphs
        return unicodedata.normalize("NFC", text)

    def _detect_explicit_instruction(self, text: str) -> Optional[str]:
        """Detects explicit language requests like 'answer in hausa' or 'in french'."""
        text_lower = text.lower()
        for lang, patterns in self.explicit_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    return lang
        return None

    def _detect_unicode_script(self, text: str) -> Optional[str]:
        """Scans for non-Latin scripts (e.g., Arabic)."""
        for lang, regex in self.unicode_ranges.items():
            if regex.search(text):
                return lang
        return None

    def _detect_diacritics(self, text: str) -> Optional[str]:
        """Scans for unique character glyphs (Hooked letters in Hausa, dotted sub-letters in Igbo/Yoruba)."""
        scores: Dict[str, int] = {lang: 0 for lang in self.language_diacritics}
        
        for lang, markers in self.language_diacritics.items():
            for marker in markers:
                scores[lang] += text.count(marker)

        highest_score_lang = max(scores, key=scores.get) # type: ignore
        if scores[highest_score_lang] > 0:
            return highest_score_lang
        return None

    def _detect_by_keywords(self, text: str) -> Optional[str]:
        """Scores language probability by token matching against language keyword banks."""
        tokens = set(re.findall(r"\b\w+\b", text, flags=re.UNICODE))
        if not tokens:
            return None

        scores: Dict[str, int] = {lang: 0 for lang in self.keywords}

        for lang, kw_list in self.keywords.items():
            kw_set = set(kw_list)
            intersection = tokens.intersection(kw_set)
            scores[lang] = len(intersection)

        max_lang, max_score = max(scores.items(), key=lambda item: item[1])

        # Return match only if at least one strong keyword matched
        if max_score > 0:
            return max_lang

        return None


# Global Singleton Instance for AI Core usage
language_detector = LanguageDetector()