import sys
import unittest
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from backend.response_builder import build_chat_response


class ResponseBuilderTests(unittest.TestCase):

    def test_marks_document_usage_when_document_chunks_exist(self):
        response = build_chat_response(
            question="What are complementary angles?",
            answer="They add up to 90 degrees.",
            metadata={
                "knowledge_used": False,
                "document_used": True,
                "feedback": "documents",
            },
        )

        self.assertEqual(
            response["question"],
            "What are complementary angles?",
        )

        self.assertFalse(response["metadata"]["knowledge_used"])
        self.assertTrue(response["metadata"]["document_used"])
        self.assertEqual(
            response["metadata"]["feedback"],
            "documents",
        )

    def test_builds_standard_chat_response(self):
        response = build_chat_response(
            question="What is physics?",
            answer="Physics studies matter and energy.",
            metadata={
                "knowledge_used": True,
                "document_used": False,
                "feedback": "knowledge",
            },
        )

        self.assertEqual(
            response["question"],
            "What is physics?",
        )

        self.assertEqual(
            response["answer"],
            "Physics studies matter and energy.",
        )

        self.assertTrue(response["metadata"]["knowledge_used"])
        self.assertFalse(response["metadata"]["document_used"])
        self.assertEqual(
            response["metadata"]["feedback"],
            "knowledge",
        )


if __name__ == "__main__":
    unittest.main()
