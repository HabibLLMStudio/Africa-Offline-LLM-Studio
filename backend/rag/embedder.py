from sentence_transformers import SentenceTransformer


class Embedder:

    def __init__(self):
        print("=" * 60)
        print("Loading Embedding Model...")

        # Small, fast, offline model loaded from the local folder
        self.model = SentenceTransformer("./local_model")

        print("Embedding Model Loaded Successfully")
        print("=" * 60)

    def embed(self, texts):
        """
        Convert text or list of texts into vectors.
        """

        return self.model.encode(
            texts,
            convert_to_numpy=True
        )


embedder = Embedder()