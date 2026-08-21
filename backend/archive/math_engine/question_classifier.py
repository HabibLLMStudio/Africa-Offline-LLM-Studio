"""
=========================================================
Africa Offline LLM Studio

Question Classifier

Author:
Habib Aliyu Yunus
=========================================================
"""


class QuestionClassifier:

    ###################################################

    def classify(self, question):

        q = question.lower()

        ###################################################
        # TEACHING REQUESTS
        ###################################################

        teaching_words = [

            "teach",

            "what is",

            "explain",

            "definition",

            "note on",

            "lesson",

            "describe",

            "meaning",

            "importance",

        ]

        ###################################################
        # SOLVING REQUESTS
        ###################################################

        solving_words = [

            "solve",

            "evaluate",

            "simplify",

            "integrate",

            "differentiate",

            "factorize",

            "matrix",

            "=",

            "+",

            "-",

            "*",

            "/",

            "^",

        ]

        ###################################################

        for word in teaching_words:

            if word in q:

                return "teach"

        ###################################################

        for word in solving_words:

            if word in q:

                return "solve"

        ###################################################

        return "chat"


classifier = QuestionClassifier()