# src/embedding.py
from sentence_transformers import SentenceTransformer
import numpy as np

class LocalEmbeddingModel:
    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed(self, texts):
        vectors = self.model.encode(texts, convert_to_numpy=True)
        vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
        return vectors.astype("float32")