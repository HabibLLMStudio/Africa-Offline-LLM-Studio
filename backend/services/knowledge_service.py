import json
import os


class KnowledgeService:

    def __init__(self):

        current = os.path.dirname(__file__)

        self.database = os.path.join(
            current,
            "..",
            "knowledge",
            "knowledge_base.json"
        )

        self.data = self.load()

    def load(self):

        try:

            with open(self.database, "r", encoding="utf-8") as file:

                return json.load(file)

        except Exception as e:

            print("Knowledge Base Error:", e)

            return []

    def search(self, question):

        question = question.lower()

        matches = []

        for item in self.data:

            keywords = item.get("keywords", [])

            for keyword in keywords:

                if keyword.lower() in question:

                    matches.append(item["content"])

                    break

        if matches:

            return {

                "found": True,

                "answer": "\n\n".join(matches)

            }

        return {

            "found": False,

            "answer": ""

        }


knowledge = KnowledgeService()