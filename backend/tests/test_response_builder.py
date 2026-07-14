import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from services.response_builder import build_chat_response


class ResponseBuilderTests(unittest.TestCase):

    def test_marks_document_usage_when_document_chunks_exist(self):
        response = build_chat_response(
            question="What are complementary angles?",
            answer="They add up to 90 degrees.",
            knowledge_result={"found": False, "answer": ""},
            document_chunks=["Complementary angles add up to 90 degrees."],
        )

        self.assertEqual(response["question"], "What are complementary angles?")
        self.assertFalse(response["knowledge_used"])
        self.assertTrue(response["document_used"])
        self.assertEqual(response["answer"], "They add up to 90 degrees.")
        self.assertEqual(response["feedback"], "documents")

    def test_marks_knowledge_usage_when_knowledge_was_found(self):
        response = build_chat_response(
            question="What is physics?",
            answer="Physics studies matter and energy.",
            knowledge_result={"found": True, "answer": "Physics studies matter and energy."},
            document_chunks=[],
        )

        self.assertTrue(response["knowledge_used"])
        self.assertFalse(response["document_used"])
        self.assertEqual(response["feedback"], "knowledge")


if __name__ == "__main__":
    unittest.main()
