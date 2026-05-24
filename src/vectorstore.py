 # src/vector_store.py
import faiss
import numpy as np

class FaissVectorStore:
    def __init__(self, dim):
        self.index = faiss.IndexFlatIP(dim)
        self.chunks = []

    def add(self, chunks, vectors):
        self.chunks.extend(chunks)
        self.index.add(vectors)

    def search(self, query_vector, top_k=3):
        scores, ids = self.index.search(query_vector, top_k)
        return [
            {"chunk": self.chunks[i], "score": float(scores[0][rank])}
            for rank, i in enumerate(ids[0])
        ]