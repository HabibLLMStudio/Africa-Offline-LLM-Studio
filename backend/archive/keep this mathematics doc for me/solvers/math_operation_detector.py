"""
=========================================================
Africa Offline LLM Studio
Professional Mathematics Intent Detector

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026

Description
-----------
Detects the mathematical intent of a user's query and
routes it to the appropriate mathematics engine or fallback
LLM pipeline.
=========================================================
"""

import re
from typing import Any, Dict


class IntentDetector:
    """Detects the mathematical intent and routing target of a user's query."""

    def detect(self, question: str) -> Dict[str, Any]:
        """Detect the mathematical intent.

        Parameters
        ----------
        question : str
            User input string.

        Returns
        -------
        Dict[str, Any]
            Standardized intent response dictionary matching:
           {
    "subject": "",

    "intent": "",

    "language": "",

    "difficulty": "",

    "exam": "",

    "expression": "",

    "engine": "",

    "confidence": 0.98,

    "is_math": True
}
        """
        if not isinstance(question, str):
            return {
                "intent": "general",
                "expression": "",
                "confidence": 0.80,
                "is_math": False,
            }

        q = question.lower().strip()

        if not q:
            return {
                "intent": "general",
                "expression": "",
                "confidence": 0.80,
                "is_math": False,
            }

        # ======================================================
        # EQUATION SOLVING
        # ======================================================
        if "=" in q:
            return {
                "intent": "solve",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # DIFFERENTIATION
        # ======================================================
        diff_keywords = (
            "differentiate",
            "derivative",
            "dy/dx",
            "d/dx",
            "find the derivative",
        )
        if any(keyword in q for keyword in diff_keywords):
            return {
                "intent": "differentiate",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # INTEGRATION
        # ======================================================
        integ_keywords = (
            "integrate",
            "integration",
            "integral",
            "∫",
        )
        if any(keyword in q for keyword in integ_keywords):
            return {
                "intent": "integrate",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # MATRICES
        # ======================================================
        matrix_keywords = (
            "matrix",
            "matrices",
            "determinant",
            "inverse matrix",
            "adjoint",
            "transpose",
            "cofactor",
        )
        if any(keyword in q for keyword in matrix_keywords):
            return {
                "intent": "matrix",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # STATISTICS
        # ======================================================
        stat_keywords = (
            "mean",
            "median",
            "mode",
            "variance",
            "standard deviation",
            "frequency",
            "quartile",
            "interquartile",
            "histogram",
            "bar chart",
            "pie chart",
            "ogive",
        )
        if any(keyword in q for keyword in stat_keywords):
            return {
                "intent": "statistics",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # PROBABILITY
        # ======================================================
        prob_keywords = (
            "probability",
            "sample space",
            "event",
            "permutation",
            "combination",
        )
        if any(keyword in q for keyword in prob_keywords):
            return {
                "intent": "probability",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # GEOMETRY
        # ======================================================
        geom_keywords = (
            "triangle",
            "circle",
            "rectangle",
            "polygon",
            "angle",
            "perimeter",
            "area",
            "volume",
            "geometry",
        )
        if any(keyword in q for keyword in geom_keywords):
            return {
                "intent": "geometry",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # TRIGONOMETRY
        # ======================================================
        trig_keywords = (
            "sin",
            "cos",
            "tan",
            "cot",
            "sec",
            "cosec",
            "trigonometry",
        )
        if any(keyword in q for keyword in trig_keywords):
            return {
                "intent": "trigonometry",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # GRAPHS
        # ======================================================
        graph_keywords = (
            "graph",
            "plot",
            "draw graph",
            "sketch",
        )
        if any(keyword in q for keyword in graph_keywords):
            return {
                "intent": "graph",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # CALCULUS
        # ======================================================
        calc_keywords = (
            "limit",
            "stationary point",
            "maximum",
            "minimum",
            "velocity",
            "acceleration",
        )
        if any(keyword in q for keyword in calc_keywords):
            return {
                "intent": "calculus",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # PURE NUMERICAL EXPRESSIONS
        # Example: 1+1, 45/9, (5+7)*2
        # ======================================================
        arithmetic_pattern = re.compile(r"^[0-9\.\+\-\*/\^\(\)\s]+$")

        if arithmetic_pattern.fullmatch(q):
            return {
                "intent": "simplify",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # ALGEBRAIC EXPRESSIONS
        # Example: 4x+7y-2x+3y, x²+3x, 5a-3b
        # ======================================================
        algebra_pattern = re.compile(r"[a-zA-Z]")
        operators = ("+", "-", "*", "/", "^", "(", ")")

        if algebra_pattern.search(q) and any(op in q for op in operators):
            return {
                "intent": "simplify",
                "expression": question,
                "confidence": 1.0,
                "is_math": True,
            }

        # ======================================================
        # WAEC / NECO / JAMB OBJECTIVE QUESTIONS
        # Example: Options matching a), b), c)...
        # ======================================================
        if re.search(r"\b[a-e]\)", q):
            return {
                "intent": "objective",
                "expression": question,
                "confidence": 1.0,
                "is_math": False,
            }

        # ======================================================
        # THEORY / DEFINITIONAL QUESTIONS
        # ======================================================
        theory_keywords = (
            "what is",
            "define",
            "state",
            "mention",
            "describe",
            "list",
            "explain",
            "advantages",
            "disadvantages",
            "difference between",
        )
        if any(keyword in q for keyword in theory_keywords):
            return {
                "intent": "theory",
                "expression": question,
                "confidence": 1.0,
                "is_math": False,
            }

        # ======================================================
        # GENERAL FALLBACK
        # ======================================================
        return {
            "intent": "general",
            "expression": "",
            "confidence": 0.80,
            "is_math": False,
        }


# Instantiation for external import
detector = IntentDetector()