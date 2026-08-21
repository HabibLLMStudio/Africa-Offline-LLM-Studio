"""
=========================================================
Africa Offline LLM Studio
AI Controller

Author:
Habib Aliyu Yunus

Africa Deep Tech Laptop LLM Challenge 2026
=========================================================
"""

from subjects.detector import SubjectDetector

# Subject modules
from subjects import mathematics
from subjects import physics
from subjects import chemistry
from subjects import biology
from subjects import programming
from subjects import computer_science
from subjects import english


class AIController:

    def __init__(self):

        self.detector = SubjectDetector()

    def process(self, question):

        subject = self.detector.detect(question)

        print(f"[AI Controller] Subject Detected: {subject}")

        if subject == "mathematics":

            return mathematics.solve(question)

        elif subject == "physics":

            return physics.solve(question)

        elif subject == "chemistry":

            return chemistry.solve(question)

        elif subject == "biology":

            return biology.solve(question)

        elif subject == "programming":

            return programming.solve(question)

        elif subject == "computer_science":

            return computer_science.solve(question)

        elif subject == "english":

            return english.solve(question)

        # Nobody handled it
        return None


controller = AIController()