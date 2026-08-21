"""
=========================================================
Africa Offline LLM Studio
Subject Detector

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

import re


class SubjectDetector:

    def __init__(self):

        self.subject_keywords = {

            "mathematics": [
                "solve",
                "equation",
                "algebra",
                "simplify",
                "differentiate",
                "integration",
                "integrate",
                "factorize",
                "matrix",
                "quadratic",
                "calculus",
                "probability",
                "statistics",
                "geometry",
                "trigonometry",
                "bodmas",
                "sympy",
                "x",
                "y="
            ],

            "physics": [
                "velocity",
                "acceleration",
                "force",
                "energy",
                "momentum",
                "work done",
                "current",
                "voltage",
                "newton",
                "motion",
                "projectile",
                "electric"
            ],

            "chemistry": [
                "atom",
                "mole",
                "acid",
                "base",
                "chemical",
                "reaction",
                "compound",
                "element",
                "periodic",
                "equation"
            ],

            "biology": [
                "cell",
                "photosynthesis",
                "respiration",
                "organ",
                "tissue",
                "dna",
                "genetics",
                "plant",
                "animal"
            ],

            "computer_science": [
                "algorithm",
                "flowchart",
                "computer",
                "cpu",
                "memory",
                "database",
                "network"
            ],

            "programming": [
                "python",
                "java",
                "javascript",
                "html",
                "css",
                "php",
                "fastapi",
                "flask",
                "django",
                "error",
                "code",
                "debug"
            ],

            "english": [
                "essay",
                "grammar",
                "comprehension",
                "letter",
                "synonym",
                "antonym"
            ]

        }

    def detect(self, question):

        q = question.lower()

        for subject, words in self.subject_keywords.items():

            for word in words:

                if re.search(r"\b" + re.escape(word) + r"\b", q):

                    return subject

        return "general"