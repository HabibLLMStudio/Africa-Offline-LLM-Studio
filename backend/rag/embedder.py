"""
Embedder module for Local LLM Studio.

Author:
    Habib Aliyu Yunus
"""

from pathlib import Path

try:
    from sentence_transformers import SentenceTransformer
    HAS_TRANSFORMERS = True
except ImportError:
    SentenceTransformer = None
    HAS_TRANSFORMERS = False


class Embedder:
    """
    SentenceTransformer wrapper supporting local models, remote HuggingFace models,
    and fallback modes for testing environments.
    """

    def __init__(self, model_name_or_path: str = "./local_model"):
        self._model = None
        
        if not HAS_TRANSFORMERS:
            print("[Embedder] Warning: sentence_transformers is not installed.")
            return

        # Resolve path to absolute path if pointing to a local directory
        target_path = Path(model_name_or_path).resolve()

        if target_path.exists() and target_path.is_dir():
            # Load local model directory using absolute path string
            try:
                self._model = SentenceTransformer(str(target_path))
                print(f"[Embedder] Loaded local model from {target_path}")
            except Exception as e:
                print(f"[Embedder] Failed to load local model at {target_path}: {e}")
        else:
            # Local directory doesn't exist; attempt default lightweight HF hub model or fallback
            fallback_model = "all-MiniLM-L6-v2"
            try:
                print(f"[Embedder] '{model_name_or_path}' not found on disk. Loading '{fallback_model}'...")
                self._model = SentenceTransformer(fallback_model)
            except Exception as e:
                print(f"[Embedder] Warning: Could not initialize embedding model: {e}")

    def embed(self, texts: list[str]) -> list[list[float]]:
        """
        Generate embedding vectors for input texts.
        Returns zero-vectors if the model is unavailable.
        """
        if not texts:
            return []

        if self._model is None:
            # Standard 384-dimension zero vector fallback
            return [[0.0] * 384 for _ in texts]

        return self._model.encode(texts, convert_to_numpy=True).tolist()


# Global singleton instance
embedder = Embedder()