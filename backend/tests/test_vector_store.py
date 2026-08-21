"""
Africa Offline AI Studio - Vector Store Tests

Module:
    backend/tests/test_vector_store.py

Description:
    Unit tests for the FAISS-backed VectorStore.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

import numpy as np

# ============================================================
# Project Path Configuration
# ============================================================
PROJECT_ROOT = Path(__file__).resolve().parents[2]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

BACKEND_ROOT = PROJECT_ROOT / "backend"
if str(BACKEND_ROOT) not in sys.path:
    sys.path.insert(0, str(BACKEND_ROOT))

# ============================================================
# Imports
# ============================================================
from rag.vector_store import VectorStore


# ============================================================
# Unit Tests
# ============================================================
class VectorStoreTests(unittest.TestCase):
    """Tests for VectorStore search-result filtering."""

    def setUp(self) -> None:
        """Create a VectorStore instance for each test."""
        self.vector_store = VectorStore()

    # --------------------------------------------------------
    # Duplicate and Weak Match Filtering
    # --------------------------------------------------------
    def test_filter_search_results_removes_duplicates_and_weak_matches(self) -> None:
        """
        Verify that weak matches are removed and duplicate
        documents are retained only once.
        """
        results = self.vector_store._filter_search_results(
            distances=np.array([0.2, 0.8, 0.3, 0.3], dtype=np.float32),
            indices=np.array([0, 1, 2, 2], dtype=np.int64),
            texts=["Alpha", "Beta", "Gamma"],
            files=["file-a.txt", "file-b.txt", "file-c.txt"],
            threshold=0.65,
        )

        self.assertEqual(len(results), 2)
        self.assertEqual(results[0]["text"], "Alpha")
        self.assertEqual(results[0]["file"], "file-a.txt")
        self.assertEqual(results[1]["text"], "Gamma")
        self.assertEqual(results[1]["file"], "file-c.txt")

        self.assertGreaterEqual(results[0]["similarity"], 0.65)
        self.assertGreaterEqual(results[1]["similarity"], 0.65)

    # --------------------------------------------------------
    # min_similarity Compatibility
    # --------------------------------------------------------
    def test_filter_accepts_min_similarity(self) -> None:
        """Verify the primary min_similarity parameter."""
        results = self.vector_store._filter_search_results(
            distances=np.array([0.2, 0.8], dtype=np.float32),
            indices=np.array([0, 1], dtype=np.int64),
            texts=["Alpha", "Beta"],
            files=["file-a.txt", "file-b.txt"],
            min_similarity=0.65,
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["text"], "Alpha")

    # --------------------------------------------------------
    # Invalid Index Handling
    # --------------------------------------------------------
    def test_invalid_indices_are_ignored(self) -> None:
        """Invalid FAISS indices should be ignored safely."""
        results = self.vector_store._filter_search_results(
            distances=np.array([0.2, 0.2, 0.2], dtype=np.float32),
            indices=np.array([0, -1, 99], dtype=np.int64),
            texts=["Alpha"],
            files=["file-a.txt"],
            threshold=0.65,
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["text"], "Alpha")

    # --------------------------------------------------------
    # Empty Results
    # --------------------------------------------------------
    def test_empty_results(self) -> None:
        """Empty FAISS results should return an empty list."""
        results = self.vector_store._filter_search_results(
            distances=np.array([], dtype=np.float32),
            indices=np.array([], dtype=np.int64),
            texts=[],
            files=[],
            threshold=0.65,
        )

        self.assertEqual(results, [])

    # --------------------------------------------------------
    # Threshold Alias
    # --------------------------------------------------------
    def test_threshold_alias(self) -> None:
        """Verify that threshold works as an alias."""
        results = self.vector_store._filter_search_results(
            distances=np.array([0.2, 0.8], dtype=np.float32),
            indices=np.array([0, 1], dtype=np.int64),
            texts=["Alpha", "Beta"],
            files=["file-a.txt", "file-b.txt"],
            threshold=0.65,
        )

        self.assertEqual(len(results), 1)
        self.assertEqual(results[0]["text"], "Alpha")


# ============================================================
# Test Runner
# ============================================================
if __name__ == "__main__":
    unittest.main(verbosity=2)