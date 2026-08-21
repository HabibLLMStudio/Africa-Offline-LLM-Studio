"""
=========================================================
Africa Offline AI Studio

Education Level Detector

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Determines the educational target level of a user query across
Primary, JSS, SSS, University, and General tiers.

Uses explicit grade detection, regional exam keyword mapping,
and multi-tier academic vocabulary scoring.
=========================================================
"""

import logging
import re
from typing import Dict, List, Optional, Set

try:
    from services.response_builder.enums import EducationLevel
except ImportError:
    # Graceful standalone fallback enum if imports are isolated during unit tests
    from enum import Enum

    class EducationLevel(str, Enum):
        PRIMARY = "PRIMARY"
        JSS = "JSS"
        SSS = "SSS"
        UNIVERSITY = "UNIVERSITY"
        GENERAL = "GENERAL"


logger = logging.getLogger(__name__)


class LevelDetector:
    """
    Multi-layered detector that maps user questions to specific academic tiers
    to calibrate AI response depth and pedagogical style.
    """

    def __init__(self):
        # Layer 1: Explicit Level Directives (Regex match for explicit targets)
        self.explicit_patterns: Dict[EducationLevel, List[str]] = {
            EducationLevel.PRIMARY: [
                r"\bprimary\s*[1-6]\b",
                r"\bbasic\s*[1-6]\b",
                r"\bnursery\b",
                r"\bkindergarten\b",
                r"\bgrade\s*[1-6]\b",
                r"\bprimary\b",
            ],
            EducationLevel.JSS: [
                r"\bjss\s*[1-3]\b",
                r"\bjunior\s*secondary\b",
                r"\bbasic\s*[7-9]\b",
                r"\bgrade\s*[7-9]\b",
                r"\bjss\b",
            ],
            EducationLevel.SSS: [
                r"\bss\s*[1-3]\b",
                r"\bsss\s*[1-3]\b",
                r"\bsenior\s*secondary\b",
                r"\bgrade\s*(?:10|11|12)\b",
                r"\bassce\b",
                r"\bshs\b",
                r"\bsss\b",
            ],
            EducationLevel.UNIVERSITY: [
                r"\b(?:100|200|300|400|500|600)\s*level\b",
                r"\bundergraduate\b",
                r"\bpostgraduate\b",
                r"\buniversity\b",
                r"\bpolytechnic\b",
                r"\btertiary\b",
                r"\bfinal\s*year\b",
            ],
        }

        # Layer 2: Examination & Regional Assessment Markers
        self.exam_keywords: Dict[EducationLevel, Set[str]] = {
            EducationLevel.JSS: {
                "bece",
                "jsce",
                "junior waec",
                "common entrance",
            },
            EducationLevel.SSS: {
                "waec",
                "neco",
                "jamb",
                "utme",
                "nabteb",
                "gce",
                "kcse",
                "wassce",
                "a-level",
                "a levels",
            },
            EducationLevel.UNIVERSITY: {
                "post-utme",
                "post utme",
                "gre",
                "msc",
                "phd",
            },
        }

        # Layer 3: Academic Vocabulary & Subject Concepts
        self.concept_keywords: Dict[EducationLevel, Set[str]] = {
            EducationLevel.PRIMARY: {
                "addition",
                "subtraction",
                "multiplication",
                "division",
                "alphabet",
                "phonics",
                "number names",
                "shapes",
                "counting",
                "spelling",
            },
            EducationLevel.JSS: {
                "basic science",
                "basic technology",
                "business studies",
                "home economics",
                "social studies",
                "algebraic processes",
                "simple equations",
                "living things",
            },
            EducationLevel.SSS: {
                "differentiation",
                "integration",
                "calculus",
                "trigonometry",
                "quadratic equation",
                "stoichiometry",
                "electromagnetism",
                "genetics",
                "organic chemistry",
                "periodic table",
                "newtonian mechanics",
            },
            EducationLevel.UNIVERSITY: {
                "laplace",
                "eigenvalue",
                "eigenvector",
                "fourier",
                "partial differential equation",
                "thermodynamics",
                "quantum mechanics",
                "machine learning",
                "compiler",
                "data structures",
                "algorithms",
                "real analysis",
                "abstract algebra",
                "fluid dynamics",
                "microeconomics",
            },
        }

        logger.info("LevelDetector initialized with 4-tier education detection strategy.")

    def detect(self, question: str) -> EducationLevel:
        """
        Main entry point for educational level detection.

        Parameters
        ----------
        question : str
            The input question or topic provided by the user.

        Returns
        -------
        EducationLevel
            Detected education level enum (PRIMARY, JSS, SSS, UNIVERSITY, GENERAL).
        """
        if not question or not question.strip():
            return EducationLevel.GENERAL

        q_clean = question.lower().strip()

        # 1. Layer 1: Check Explicit Patterns (Highest Priority)
        explicit_level = self._detect_explicit(q_clean)
        if explicit_level:
            logger.debug(f"Level matched via explicit pattern: {explicit_level}")
            return explicit_level

        # 2. Layer 2: Check Regional Examination Keywords
        exam_level = self._detect_exam_keywords(q_clean)
        if exam_level:
            logger.debug(f"Level matched via exam keywords: {exam_level}")
            return exam_level

        # 3. Layer 3: Academic & Subject Vocabulary Scoring
        concept_level = self._detect_concepts(q_clean)
        if concept_level:
            logger.debug(f"Level matched via concept vocabulary: {concept_level}")
            return concept_level

        # 4. Layer 4: Default Fallback
        logger.debug("No specific level signals found. Defaulting to 'EducationLevel.GENERAL'")
        return EducationLevel.GENERAL

    def _detect_explicit(self, text: str) -> Optional[EducationLevel]:
        """Scans for explicit level markers like 'JSS2', 'WAEC', '100 level'."""
        for level, patterns in self.explicit_patterns.items():
            for pattern in patterns:
                if re.search(pattern, text):
                    return level
        return None

    def _detect_exam_keywords(self, text: str) -> Optional[EducationLevel]:
        """Scans for regional standardized exam acronyms."""
        tokens = set(re.findall(r"\b\w+(?:-\w+)?\b", text))
        for level, exams in self.exam_keywords.items():
            if not tokens.isdisjoint(exams):
                return level
            # Handle multi-word exam phrases (e.g. "junior waec")
            for exam_phrase in exams:
                if " " in exam_phrase and exam_phrase in text:
                    return level
        return None

    def _detect_concepts(self, text: str) -> Optional[EducationLevel]:
        """Scores level density by matching words against domain vocabulary."""
        scores: Dict[EducationLevel, int] = {
            EducationLevel.PRIMARY: 0,
            EducationLevel.JSS: 0,
            EducationLevel.SSS: 0,
            EducationLevel.UNIVERSITY: 0,
        }

        # Check for phrase or keyword hits
        for level, concepts in self.concept_keywords.items():
            for concept in concepts:
                if concept in text:
                    scores[level] += 1

        highest_level = max(scores, key=scores.get) # type: ignore
        if scores[highest_level] > 0:
            return highest_level

        return None


# Global Singleton Instance
level_detector = LevelDetector()