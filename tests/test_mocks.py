# tests/test_mocks.py
class MockTextEmbeddingModel:
    @classmethod
    def from_pretrained(cls, name):
        return cls()

    def get_embeddings(self, texts):
        return [[0.1, 0.2, 0.3] for _ in texts]

def test_mock_vertex_embedding_model():
    model = MockTextEmbeddingModel.from_pretrained("textembedding-gecko")
    vectors = model.get_embeddings(["hello"])
    assert len(vectors[0]) == 3