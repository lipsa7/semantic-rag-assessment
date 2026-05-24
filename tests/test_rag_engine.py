# tests/test_rag_engine.py
from src.query_expander import MockGenerativeModel

def test_query_expansion_changes_query():
    expander = MockGenerativeModel()
    original = "How does the system handle peak load?"
    expanded = expander.rewrite(original)
    assert expanded != original
    assert "autoscaling" in expanded