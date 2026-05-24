# Semantic RAG Assessment

## Overview

This project implements a local Retrieval-Augmented Generation (RAG) pipeline for semantic search and retrieval benchmarking.

The system compares two retrieval strategies:

1. Strategy A — Raw Vector Search  
   Direct embedding-based semantic retrieval.

2. Strategy B — AI-Enhanced Retrieval  
   Query expansion using a mocked GenerativeModel before semantic search.

The objective is to evaluate how query expansion impacts retrieval quality.

---

## Features

- Local embedding generation using sentence-transformers
- FAISS vector similarity search
- Query expansion using mocked GenerativeModel
- Retrieval benchmarking for multiple complex queries
- Pytest-based unit tests
- Mocked Vertex AI embedding and generation behavior
- Modular architecture for embedding, storage, and retrieval

---

## Project Structure

```text
semantic-rag-assessment/
├── src/
│   ├── __init__.py
│   ├── embedding.py
│   ├── vector_store.py
│   ├── query_expander.py
│   ├── rag_engine.py
│   └── benchmark.py
│
├── tests/
│   ├── test_rag_engine.py
│   └── test_mocks.py
│
├── data/
│   └── technical_docs.txt
│
├── retrieval_benchmark.md
├── requirements.txt
└── README.md
Technologies Used
Python
sentence-transformers
FAISS
NumPy
Pytest
Setup

Create virtual environment:

python -m venv venv

Activate virtual environment (PowerShell):

.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt
Run Benchmark

Run retrieval benchmarking:

python src/benchmark.py
Run Tests

Execute unit tests:

python -m pytest tests
Retrieval Strategies
Strategy A — Raw Vector Search

The user query is directly embedded using the sentence-transformers model and searched against the vector database.

Strategy B — AI-Enhanced Retrieval

The user query is first rewritten using a mocked GenerativeModel to improve semantic context before embedding and retrieval.

Example:

Input Query:

How are failures recovered?

Expanded Query:

fault tolerance retry circuit breaker backup failover disaster recovery
Similarity Metric

Cosine similarity was selected because semantic embeddings are best compared using directional similarity rather than raw magnitude distance.

Implementation approach:

Embeddings normalized to unit vectors
FAISS inner-product search used to simulate cosine similarity
Chunking Strategy

Text data is ingested from a raw text file and chunked at paragraph level to preserve semantic coherence while maintaining retrieval granularity.

Production Migration to Vertex AI

Current Local Components:

sentence-transformers
FAISS

Production Replacements:

Vertex AI textembedding-gecko
Vertex AI Matching Engine (Vector Search)

Potential production enhancements:

Metadata filtering
Hybrid BM25 + vector retrieval
Reranking models
Chunk provenance tracking
Distributed indexing
Real-time ingestion pipelines
Testing

The project includes pytest-based unit tests for:

Query expansion behavior
Mocked embedding model behavior
Retrieval pipeline validation

Test Result:

2 tests passed successfully

Benchmark Report

Detailed retrieval comparison results are available in:

retrieval_benchmark.md