"""
Africa Offline AI Studio - Vector Store

Author:
    Habib Aliyu Yunus

Challenge:
    Africa Deep Tech Laptop LLM Challenge 2026

Description:
    Production-grade FAISS Vector Store manager for Local LLM Studio.
"""

from __future__ import annotations

import os
import pickle
from typing import Any, Optional

try:
    import faiss
    import numpy as np
    HAS_FAISS = True
except ImportError:
    faiss = None
    np = None
    HAS_FAISS = False

from rag.embedder import embedder


class VectorStore:
    """
    FAISS-based vector store for the Local LLM Studio RAG system.
    Features:
    - FAISS IndexFlatL2
    - L2 normalization for cosine-similarity behavior
    - Similarity threshold filtering
    - Duplicate-result removal
    - Persistent index and metadata storage
    """

    VERSION = "1.0.0"

    def __init__(
        self,
        dimension: int = 384,
        db_folder: str = "vector_db",
    ) -> None:
        self.dimension = dimension
        self.db_folder = db_folder

        os.makedirs(self.db_folder, exist_ok=True)

        self.index_file = os.path.join(
            self.db_folder,
            "index.faiss",
        )

        self.texts_file = os.path.join(
            self.db_folder,
            "texts.pkl",
        )

        self.files_file = os.path.join(
            self.db_folder,
            "files.pkl",
        )

        self.texts: list[str] = []
        self.files: list[str] = []

        if HAS_FAISS:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.load_database()
        else:
            self.index = None
            print(
                "[VectorStore] WARNING: FAISS is not installed. "
                "RAG features are disabled."
            )

    # =========================================================
    # LOAD DATABASE
    # =========================================================

    def load_database(self) -> None:
        """Load the FAISS index and associated metadata."""

        if not HAS_FAISS:
            return

        if not (
            os.path.exists(self.index_file)
            and os.path.exists(self.texts_file)
            and os.path.exists(self.files_file)
        ):
            return

        try:
            print("=" * 60)
            print("Loading Existing Vector Database...")
            print("=" * 60)

            self.index = faiss.read_index(self.index_file)

            with open(self.texts_file, "rb") as file:
                self.texts = pickle.load(file)

            with open(self.files_file, "rb") as file:
                self.files = pickle.load(file)

            print(
                f"Loaded {len(self.texts)} chunks "
                f"across {len(set(self.files))} files."
            )

            print("=" * 60)

        except Exception as exc:
            print(
                f"[VectorStore] WARNING: Could not load database: {exc}"
            )

            self.texts = []
            self.files = []
            self.index = faiss.IndexFlatL2(self.dimension)

    # =========================================================
    # SAVE DATABASE
    # =========================================================

    def save_database(self) -> None:
        """Persist FAISS index and metadata to disk."""

        if not HAS_FAISS or self.index is None:
            return

        faiss.write_index(
            self.index,
            self.index_file,
        )

        with open(self.texts_file, "wb") as file:
            pickle.dump(self.texts, file)

        with open(self.files_file, "wb") as file:
            pickle.dump(self.files, file)

    # =========================================================
    # ADD DOCUMENT
    # =========================================================

    def add_document(
        self,
        filename: str,
        chunks: list[str],
    ) -> None:
        """
        Add document chunks to the vector database.
        """

        if (
            not HAS_FAISS
            or self.index is None
            or not chunks
        ):
            return

        embeddings = embedder.embed(chunks)

        np_embeddings = np.asarray(
            embeddings,
            dtype="float32",
        )

        if np_embeddings.ndim != 2:
            raise ValueError(
                "Embeddings must be a 2-dimensional array."
            )

        if np_embeddings.shape[1] != self.dimension:
            raise ValueError(
                f"Embedding dimension mismatch. "
                f"Expected {self.dimension}, "
                f"received {np_embeddings.shape[1]}."
            )

        faiss.normalize_L2(np_embeddings)

        self.index.add(np_embeddings)

        self.texts.extend(chunks)
        self.files.extend(
            [filename] * len(chunks)
        )

        self.save_database()

    # =========================================================
    # SIMILARITY CALCULATION
    # =========================================================

    @staticmethod
    def _compute_similarity(
        l2_sq_distance: float,
    ) -> float:
        """
        Convert squared L2 distance between normalized vectors
        into cosine similarity.

        For normalized vectors:

            cosine_similarity = 1 - (L2_squared_distance / 2)
        """

        similarity = 1.0 - (
            float(l2_sq_distance) / 2.0
        )

        return max(
            0.0,
            min(1.0, similarity),
        )

    # =========================================================
    # FILTER SEARCH RESULTS
    # =========================================================

    def _filter_search_results(
        self,
        distances: Any,
        indices: Any,
        texts: list[str],
        files: list[str],
        min_similarity: float = 0.65,
        *,
        threshold: Optional[float] = None,
    ) -> list[dict[str, Any]]:
        """
        Filter FAISS results.

        Supports both:

            min_similarity=0.65

        and the compatibility alias:

            threshold=0.65
        """

        if not HAS_FAISS or np is None:
            return []

        if threshold is not None:
            min_similarity = threshold

        try:
            min_similarity = float(
                min_similarity
            )
        except (TypeError, ValueError) as exc:
            raise ValueError(
                "min_similarity must be numeric."
            ) from exc

        if not 0.0 <= min_similarity <= 1.0:
            raise ValueError(
                "min_similarity must be between 0.0 and 1.0."
            )

        if len(texts) != len(files):
            raise ValueError(
                "texts and files must have the same length."
            )

        distance_values = (
            distances[0]
            if np.ndim(distances) > 1
            else distances
        )

        index_values = (
            indices[0]
            if np.ndim(indices) > 1
            else indices
        )

        results: list[dict[str, Any]] = []

        seen: set[tuple[str, str]] = set()

        for distance, index in zip(
            distance_values,
            index_values,
        ):
            try:
                index = int(index)
            except (TypeError, ValueError):
                continue

            if index < 0 or index >= len(texts):
                continue

            similarity = self._compute_similarity(
                distance
            )

            if similarity < min_similarity:
                continue

            text = str(texts[index])
            filename = str(files[index])

            duplicate_key = (
                filename,
                text,
            )

            if duplicate_key in seen:
                continue

            seen.add(duplicate_key)

            results.append(
                {
                    "text": text,
                    "file": filename,
                    "similarity": similarity,
                    "index": index,
                }
            )

        return results

    # =========================================================
    # SEARCH
    # =========================================================

    def search(
        self,
        question: str,
        top_k: int = 3,
        min_similarity: float = 0.65,
    ) -> list[dict[str, Any]]:
        """
        Search the vector database for relevant document chunks.
        """

        if not question or not question.strip():
            return []

        if (
            not HAS_FAISS
            or self.index is None
            or len(self.texts) == 0
        ):
            return []

        if top_k <= 0:
            return []

        query_embedding = embedder.embed(
            [question]
        )

        np_query = np.asarray(
            query_embedding,
            dtype="float32",
        )

        if np_query.ndim != 2:
            raise ValueError(
                "Query embedding must be 2-dimensional."
            )

        if np_query.shape[1] != self.dimension:
            raise ValueError(
                f"Query embedding dimension mismatch. "
                f"Expected {self.dimension}, "
                f"received {np_query.shape[1]}."
            )

        faiss.normalize_L2(np_query)

        distances, indices = self.index.search(
            np_query,
            top_k,
        )

        return self._filter_search_results(
            distances=distances,
            indices=indices,
            texts=self.texts,
            files=self.files,
            min_similarity=min_similarity,
        )

    # =========================================================
    # CLEAR DATABASE
    # =========================================================

    def clear_database(self) -> None:
        """Clear all vectors and stored document metadata."""

        self.texts = []
        self.files = []

        if HAS_FAISS:
            self.index = faiss.IndexFlatL2(
                self.dimension
            )
            self.save_database()

        print("Vector Database Cleared")


# =========================================================
# SHARED VECTOR STORE INSTANCE
# =========================================================
vector_store = VectorStore()