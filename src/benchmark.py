# src/benchmark.py
from embedding import LocalEmbeddingModel
from vectorstore import FaissVectorStore
from query_expander import MockGenerativeModel
from rag_engine import RAGEngine

def load_and_chunk_documents(file_path: str):
    with open(file_path, "r", encoding="utf-8") as file:
        raw_text = file.read()

    chunks = [
        chunk.strip()
        for chunk in raw_text.split("\n\n")
        if chunk.strip()
    ]

    return chunks


chunks = load_and_chunk_documents("data/technical_docs.txt")

queries = [
    "How does the system handle peak load?",
    "How is data protected?",
    "How are failures recovered?"
]

embedder = LocalEmbeddingModel()
dim = embedder.embed(["test"]).shape[1]

store = FaissVectorStore(dim)
engine = RAGEngine(embedder, store, MockGenerativeModel())
engine.ingest(chunks)

for q in queries:
    print("\nQUERY:", q)
    print("Strategy A:", engine.retrieve_raw(q))
    print("Strategy B:", engine.retrieve_expanded(q))