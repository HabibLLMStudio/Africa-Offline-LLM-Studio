"""
=========================================================
Africa Offline AI Studio

Detection Pipeline Orchestrator

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Centralized singleton orchestrator coordinating individual specialized detector
classes (Subject, Intent, Language, Level, Difficulty, Exam) into a single pass.
=========================================================
"""

import logging
import threading
from typing import Any, Dict, Optional

from detectors.detectors import (
    DifficultyDetector,
    ExamDetector,
    IntentDetector,
    LanguageDetector,
    LevelDetector,
    SubjectDetector,
)

logger = logging.getLogger(__name__)


class DetectionPipeline:
    """
    Thread-safe Singleton orchestrator that executes multi-vector query classification
    by combining specialized sub-detectors.
    """

    _instance: Optional["DetectionPipeline"] = None
    _lock: threading.Lock = threading.Lock()

    def __new__(cls) -> "DetectionPipeline":
        with cls._lock:
            if cls._instance is None:
                cls._instance = super().__new__(cls)
                cls._instance._subject_detector = SubjectDetector()
                cls._instance._intent_detector = IntentDetector()
                cls._instance._language_detector = LanguageDetector()
                cls._instance._level_detector = LevelDetector()
                cls._instance._difficulty_detector = DifficultyDetector()
                cls._instance._exam_detector = ExamDetector()
            return cls._instance

    def __init__(self) -> None:
        # Initialized once inside __new__ singleton constructor
        pass

    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """
        Orchestrates all specialized sub-detectors over the query and context.

        Parameters
        ----------
        query : str
            Raw text query from user input.
        context : Optional[Dict[str, Any]]
            Session context (language, user preferences, explicit overrides).

        Returns
        -------
        Dict[str, Any]
            Unified analysis dictionary containing intent, subject, language,
            level, difficulty, exam, and overall confidence score.
        """
        ctx = context or {}
        clean_query = query.strip()

        results = {
            "subject": self._subject_detector.detect(clean_query, ctx),
            "intent": self._intent_detector.detect(clean_query, ctx),
            "language": self._language_detector.detect(clean_query, ctx),
            "level": self._level_detector.detect(clean_query, ctx),
            "difficulty": self._difficulty_detector.detect(clean_query, ctx),
            "exam": self._exam_detector.detect(clean_query, ctx),
            "confidence": 0.95,
        }

        logger.info(
            f"[DetectionPipeline] Multi-Vector Analysis Complete | "
            f"Subject: {results['subject']} | Intent: {results['intent']} | "
            f"Exam: {results['exam'] or 'None'} | Confidence: {results['confidence']}"
        )

        return results


# Global singleton instance export
detection_pipeline = DetectionPipeline()