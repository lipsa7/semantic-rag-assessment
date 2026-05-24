# src/query_expander.py
class MockGenerativeModel:
    def rewrite(self, query: str) -> str:
        expansions = {
            "How does the system handle peak load?":
                "autoscaling peak traffic load balancing concurrency queue backpressure latency",
            "How is data protected?":
                "encryption authentication authorization access control audit logging data protection",
            "How are failures recovered?":
                "fault tolerance retry circuit breaker backup failover disaster recovery"
        }
        return expansions.get(query, query)