import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from llm import _extract_answer_from_context


class LlmExtractionTests(unittest.TestCase):

    def test_extracts_direct_definition_for_complementary_angles(self):
        context = "Complementary Angles Two angles that add up to 90° Example 1: 30° and 60° are complementary"
        answer = _extract_answer_from_context("What is complementary angle?", context)

        self.assertEqual(answer, "Complementary angles are two angles that add up to 90°.")


if __name__ == "__main__":
    unittest.main()
