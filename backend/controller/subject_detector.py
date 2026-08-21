"""
=========================================================
Africa Offline LLM Studio
Subject Detector

Author:
Habib Aliyu Yunus
=========================================================
"""

import re


class SubjectDetector:

    def detect(self, question: str):
        q = question.lower()

        # =====================================================
        # MATHEMATICS
        # =====================================================

        math_keywords = [
            "solve",
            "evaluate",
            "compute",
            "calculate",
            "simplify",
            "expand",
            "factor",
            "find x",
            "find y",
            "differentiate",
            "derivative",
            "integrate",
            "integration",
            "limit",
            "matrix",
            "determinant",
            "equation",
            "quadratic",
            "linear equation",
            "polynomial",
            "calculus",
            "statistics",
            "probability",
            "algebra",
            "geometry",
            "trigonometry",
            "mean",
            "median",
            "mode",
            "variance",
            "standard deviation",
            "perimeter",
            "area",
            "volume",
            "circumference",
            "ratio",
            "percentage",
            "fraction",
            "decimal",
            "indices",
            "powers",
            "roots",
            "square root",
            "cube root",
            "bodmas",
            "pemdas",
        ]

        exam_math = [
            "what is the value",
            "find the value",
            "find",
            "evaluate",
            "calculate",
            "simplify",
            "compute",
            "work out",
            "hcf",
            "lcm",
        ]

        # keywords
        if any(k in q for k in math_keywords):
            return "mathematics"

        # exam wording
        if any(k in q for k in exam_math):
            return "mathematics"

        # equations
        if "=" in q:
            return "mathematics"

        # powers
        if "^" in q or "²" in q or "³" in q:
            return "mathematics"

        # operators
        if any(op in q for op in ["+", "-", "*", "/", "×", "÷"]):
            return "mathematics"

        # variables
        if re.search(r"\d+\s*[a-zA-Z]", q):
            return "mathematics"

        # numeric expressions
        if re.search(r"\d+\s*[\+\-\*/×÷]\s*\d+", q):
            return "mathematics"

        # mathematical symbols
        if re.search(r"[=+\-*/^√∫πΣ]", q):
            return "mathematics"

        # =====================================================
        # PHYSICS
        # =====================================================

        physics = [
            "velocity",
            "acceleration",
            "force",
            "work done",
            "power",
            "current",
            "voltage",
            "momentum",
            "energy",
            "wave",
            "gravity",
            "lens",
            "mirror",
            "projectile",
        ]

        if any(k in q for k in physics):
            return "physics"

        # =====================================================
        # CHEMISTRY
        # =====================================================

        chemistry = [
            "mole",
            "acid",
            "base",
            "reaction",
            "chemical",
            "atom",
            "electron",
            "bond",
            "ph",
            "stoichiometry",
        ]

        if any(k in q for k in chemistry):
            return "chemistry"

        # =====================================================
        # BIOLOGY
        # =====================================================

        biology = [
            "cell",
            "mitosis",
            "meiosis",
            "photosynthesis",
            "respiration",
            "organism",
            "dna",
            "gene",
            "protein",
            "blood",
        ]

        if any(k in q for k in biology):
            return "biology"

        # =====================================================
        # PROGRAMMING
        # =====================================================

        programming = [
            "python",
            "javascript",
            "java",
            "html",
            "css",
            "php",
            "fastapi",
            "django",
            "flask",
            "c++",
            "algorithm",
            "function",
            "variable",
            "class",
            "loop",
            "array",
            "exception",
            "error",
            "debug",
        ]

        if any(k in q for k in programming):
            return "programming"

        # =====================================================
        # ENGLISH
        # =====================================================

        english = [
            "essay",
            "letter",
            "grammar",
            "comprehension",
            "synonym",
            "antonym",
            "tense",
            "noun",
            "verb",
            "adjective",
        ]

        if any(k in q for k in english):
            return "english"

        # =====================================================
        # GENERAL
        # =====================================================

        return "general"


detector = SubjectDetector()