import os
import pickle

import faiss
import numpy as np

from rag.embedder import embedder


class VectorStore:

    def __init__(self):

        # Embedding dimension
        self.dimension = 384

        # Database folder
        self.db_folder = "vector_db"
        os.makedirs(self.db_folder, exist_ok=True)

        # Database files
        self.index_file = os.path.join(self.db_folder, "index.faiss")
        self.texts_file = os.path.join(self.db_folder, "texts.pkl")
        self.files_file = os.path.join(self.db_folder, "files.pkl")

        # Default empty database
        self.index = faiss.IndexFlatL2(self.dimension)
        self.texts = []
        self.files = []

        # Load existing database if available
        self.load_database()

    # -----------------------------------
    # Load database
    # -----------------------------------
    def load_database(self):

        if os.path.exists(self.index_file):

            print("=" * 60)
            print("Loading Existing Vector Database...")
            print("=" * 60)

            self.index = faiss.read_index(self.index_file)

            with open(self.texts_file, "rb") as f:
                self.texts = pickle.load(f)

            with open(self.files_file, "rb") as f:
                self.files = pickle.load(f)

            print(f"Loaded {len(self.texts)} chunks.")
            print("=" * 60)

    # -----------------------------------
    # Save database
    # -----------------------------------
    def save_database(self):

        faiss.write_index(
            self.index,
            self.index_file
        )

        with open(self.texts_file, "wb") as f:
            pickle.dump(self.texts, f)

        with open(self.files_file, "wb") as f:
            pickle.dump(self.files, f)

        print("=" * 60)
        print("Vector Database Saved Successfully")
        print("=" * 60)

    # -----------------------------------
    # Add document
    # -----------------------------------
    def add_document(self, filename, chunks):

        embeddings = embedder.embed(chunks)

        self.index.add(
            np.array(
                embeddings,
                dtype="float32"
            )
        )

        for chunk in chunks:
            self.texts.append(chunk)
            self.files.append(filename)

        self.save_database()

    @staticmethod
    def _filter_search_results(distances, indices, texts, files, threshold=1.5):
        results = []
        seen = set()

        distance_values = distances[0] if np.ndim(distances) > 1 else distances
        index_values = indices[0] if np.ndim(indices) > 1 else indices

        for distance, idx in zip(distance_values, index_values):
            if idx == -1:
                continue
            if idx >= len(texts):
                continue
            if distance > threshold:
                continue

            chunk = texts[idx]
            if chunk in seen:
                continue

            seen.add(chunk)
            results.append({
                "text": chunk,
                "distance": float(distance),
                "file": files[idx],
            })

        return results

    # -----------------------------------
    # Search
    # -----------------------------------
    def search(self, question, top_k=3, threshold=1.5):

        if len(self.texts) == 0:
            return []

        query_embedding = embedder.embed([question])

        distances, indices = self.index.search(
            np.array(query_embedding, dtype="float32"),
            top_k
        )

        return self._filter_search_results(
            distances=distances,
            indices=indices,
            texts=self.texts,
            files=self.files,
            threshold=threshold,
        )

    # -----------------------------------
    # Clear database
    # -----------------------------------
    def clear_database(self):

        self.index = faiss.IndexFlatL2(self.dimension)

        self.texts = []

        self.files = []

        self.save_database()

        print("Vector Database Cleared")


vector_store = VectorStore()