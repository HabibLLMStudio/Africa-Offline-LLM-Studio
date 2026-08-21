"""
=========================================================
Africa Offline AI Studio

Individual Specialized Detectors

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Independent classification classes handling subject, intent, language,
education level, difficulty, and regional exam context detection.
=========================================================
"""

from typing import Any, Dict, Optional


class SubjectDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        ctx = context or {}
        if ctx.get("subject"):
            return str(ctx["subject"]).strip().lower()
        q_lower = query.lower()
        if any(w in q_lower for w in ["solve", "equation", "x=", "integral", "derivative", "calculus", "math", "algebra"]):
            return "mathematics"
        if any(w in q_lower for w in ["force", "velocity", "gravity", "mass", "joule", "physics", "speed"]):
            return "physics"
        if any(w in q_lower for w in ["acid", "base", "element", "compound", "reaction", "mole", "chemistry"]):
            return "chemistry"
        if any(w in q_lower for w in ["culture", "society", "citizen", "government", "social study", "civics"]):
            return "social_studies"
        if any(w in q_lower for w in ["def", "class", "import", "python", "code", "function", "programming"]):
            return "programming"
        return "general"


class IntentDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        ctx = context or {}
        if ctx.get("intent"):
            return str(ctx["intent"]).strip().lower()
        q_lower = query.lower()
        if any(w in q_lower for w in ["explain", "teach", "what is", "how does"]):
            return "teach"
        if any(w in q_lower for w in ["solve", "calculate", "find", "evaluate"]):
            return "solve"
        if any(w in q_lower for w in ["graph", "plot", "draw"]):
            return "graph"
        return "general"


class LanguageDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        ctx = context or {}
        return ctx.get("language", "en")


class LevelDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        ctx = context or {}
        return ctx.get("level", "secondary")


class DifficultyDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> str:
        ctx = context or {}
        return ctx.get("difficulty", "medium")


class ExamDetector:
    def detect(self, query: str, context: Optional[Dict[str, Any]] = None) -> Optional[str]:
        ctx = context or {}
        if ctx.get("exam"):
            return str(ctx["exam"]).upper()
        q_lower = query.lower()
        for exam in ["jamb", "waec", "neco", "jss"]:
            if exam in q_lower:
                return exam.upper()
        return None