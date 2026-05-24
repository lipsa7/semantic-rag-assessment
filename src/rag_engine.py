# src/rag_engine.py
class RAGEngine:
    def __init__(self, embedder, vector_store, query_expander=None):
        self.embedder = embedder
        self.vector_store = vector_store
        self.query_expander = query_expander

    def ingest(self, chunks):
        vectors = self.embedder.embed(chunks)
        self.vector_store.add(chunks, vectors)

    def retrieve_raw(self, query, top_k=3):
        q_vec = self.embedder.embed([query])
        return self.vector_store.search(q_vec, top_k)

    def retrieve_expanded(self, query, top_k=3):
        expanded_query = self.query_expander.rewrite(query)
        q_vec = self.embedder.embed([expanded_query])
        return {
            "expanded_query": expanded_query,
            "results": self.vector_store.search(q_vec, top_k)
        }