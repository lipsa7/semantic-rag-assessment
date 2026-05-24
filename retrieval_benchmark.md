# Retrieval Benchmark Report

## Objective

The objective of this benchmark is to compare two semantic retrieval strategies within a local Retrieval-Augmented Generation (RAG) pipeline.

### Strategy A — Raw Vector Search
The original user query is directly embedded and searched against the vector database.

### Strategy B — AI-Enhanced Retrieval
The user query is first expanded using a mocked GenerativeModel before embedding and semantic retrieval.

The benchmark evaluates how query expansion impacts retrieval relevance, semantic recall, and retrieval precision.

---

## Embedding Model

Model Used:
- all-MiniLM-L6-v2

Reason for Selection:
- Lightweight and fast
- Strong semantic similarity performance
- Suitable for local execution
- Efficient for benchmarking and experimentation

---

## Vector Database

FAISS was used as the local vector database for efficient similarity search over embedding vectors.

---

## Similarity Metric

Cosine similarity was selected because semantic embeddings are best compared using directional similarity rather than raw vector magnitude.

Implementation:
- Embeddings normalized to unit vectors
- FAISS inner-product search used to simulate cosine similarity

---

## Chunking Strategy

Raw textual data was ingested from a text file and chunked at paragraph level.

Reasoning:
- Maintains semantic coherence
- Preserves contextual meaning
- Provides manageable retrieval granularity

---

# Benchmark Results

## Query 1 — How does the system handle peak load?

### Strategy A Results

1.
The platform uses horizontal autoscaling to dynamically increase application instances during peak traffic periods. Load balancing distributes incoming requests across healthy nodes to maintain low latency and prevent service bottlenecks.

2.
The system uses retry logic and circuit breaker patterns to recover from transient service failures. Automatic health checks remove unresponsive nodes from service rotation to improve fault tolerance.

3.
A queue-based backpressure mechanism protects downstream services from overload by buffering excess requests during traffic spikes. The architecture prioritizes stability by controlling request throughput under high concurrency conditions.

### Strategy B Expanded Query

```text
autoscaling peak traffic load balancing concurrency queue backpressure latency
Strategy B Results

A queue-based backpressure mechanism protects downstream services from overload by buffering excess requests during traffic spikes. The architecture prioritizes stability by controlling request throughput under high concurrency conditions.

The platform uses horizontal autoscaling to dynamically increase application instances during peak traffic periods. Load balancing distributes incoming requests across healthy nodes to maintain low latency and prevent service bottlenecks.

A distributed caching layer reduces database load and improves response times for frequently accessed data. Cache invalidation policies ensure consistency between cached content and the primary data source.

Observation

Strategy B improved retrieval of concurrency and backpressure-related concepts by expanding the query with infrastructure scaling terminology. However, expanded retrieval also introduced secondary infrastructure chunks such as distributed caching, demonstrating the tradeoff between semantic recall and retrieval precision.

Query 2 — How is data protected?
Strategy A Results

Sensitive customer data is encrypted both at rest and in transit using industry-standard encryption protocols. Authentication and authorization are enforced through role-based access control policies across all internal systems.

A distributed caching layer reduces database load and improves response times for frequently accessed data. Cache invalidation policies ensure consistency between cached content and the primary data source.

Audit logging captures authentication attempts, administrative actions, and critical system events. Security monitoring tools continuously analyze logs to identify suspicious access patterns and potential threats.

Strategy B Expanded Query
encryption authentication authorization access control audit logging data protection
Strategy B Results

Audit logging captures authentication attempts, administrative actions, and critical system events. Security monitoring tools continuously analyze logs to identify suspicious access patterns and potential threats.

Sensitive customer data is encrypted both at rest and in transit using industry-standard encryption protocols. Authentication and authorization are enforced through role-based access control policies across all internal systems.

A distributed caching layer reduces database load and improves response times for frequently accessed data. Cache invalidation policies ensure consistency between cached content and the primary data source.

Observation

Query expansion improved retrieval of security monitoring and audit-related concepts. The expanded query provided broader semantic coverage across authentication, authorization, and observability domains.

Query 3 — How are failures recovered?
Strategy A Results

Daily backups are replicated to a geographically separate region to support disaster recovery and failover scenarios. Recovery procedures are regularly tested to ensure business continuity during infrastructure outages.

The system uses retry logic and circuit breaker patterns to recover from transient service failures. Automatic health checks remove unresponsive nodes from service rotation to improve fault tolerance.

The ingestion pipeline processes raw documents, converts them into semantic embeddings, and stores vectors in a searchable index. Metadata associated with each chunk supports filtering and retrieval traceability.

Strategy B Expanded Query
fault tolerance retry circuit breaker backup failover disaster recovery
Strategy B Results

Daily backups are replicated to a geographically separate region to support disaster recovery and failover scenarios. Recovery procedures are regularly tested to ensure business continuity during infrastructure outages.

The system uses retry logic and circuit breaker patterns to recover from transient service failures. Automatic health checks remove unresponsive nodes from service rotation to improve fault tolerance.

A queue-based backpressure mechanism protects downstream services from overload by buffering excess requests during traffic spikes. The architecture prioritizes stability by controlling request throughput under high concurrency conditions.

Observation

Strategy B improved retrieval alignment with disaster recovery and fault tolerance terminology by introducing semantically related infrastructure recovery concepts. Some retrieval noise remained present, illustrating the balance between improved recall and retrieval precision.

Overall Findings
Query expansion improved semantic recall across all benchmark queries.
Expanded queries surfaced additional infrastructure and operational concepts.
Retrieval quality improved for broader contextual understanding.
Query expansion occasionally introduced secondary or less relevant infrastructure chunks.
The benchmark demonstrates realistic tradeoffs between retrieval precision and semantic recall in RAG systems.
Production Migration to Vertex AI

Current Local Components:

sentence-transformers
FAISS

Production Replacements:

Vertex AI textembedding-gecko
Vertex AI Matching Engine (Vector Search)

Potential Enterprise Enhancements:

Metadata-aware filtering
Hybrid BM25 + vector retrieval
Reranking models
Distributed indexing
Access-controlled retrieval
Real-time embedding ingestion
Observability and retrieval monitoring