import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from rag.vector_store import VectorStore


class VectorStoreTests(unittest.TestCase):

    def test_filter_search_results_removes_duplicates_and_weak_matches(self):
        results = VectorStore._filter_search_results(
            distances=np.array([0.2, 0.8, 0.3, 0.3]),
            indices=np.array([0, 1, 2, 2]),
            texts=["Alpha", "Beta", "Gamma"],
            files=["file-a.txt", "file-b.txt", "file-c.txt"],
            threshold=0.65,
        )

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["text"], "Alpha")
        self.assertEqual(results[0]["file"], "file-a.txt")
        self.assertEqual(results[1]["text"], "Gamma")
        self.assertEqual(results[1]["file"], "file-c.txt")


if __name__ == "__main__":
    unittest.main()
