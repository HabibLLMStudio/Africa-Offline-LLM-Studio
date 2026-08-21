"""
=========================================================
Africa Offline LLM Studio

Master AI Controller

Author:
Habib Aliyu Yunus
=========================================================
"""

from math_engine.question_classifier import classifier
from math_engine.teacher import teacher
from math_engine.math_router import router


class AIController:

    def process(self, question):

        mode = classifier.classify(question)

        ###################################################

        if mode == "teach":

            lesson = teacher.teach(question)

            if lesson:

                return lesson

        ###################################################

        if mode == "solve":

            answer = router.route(question)

            if answer:

                return answer

        ###################################################
        # Anything else goes to the LLM
        ###################################################

        return None


controller = AIController()