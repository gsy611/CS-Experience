from sentence_transformers import SentenceTransformer
"""将文本变成计算机可以比较的数字向量"""
class TextEmbedder:

    def __init__(self):

        self.model = SentenceTransformer(
            "sentence-transformers/all-MiniLM-L6-v2"
        )

    def encode(self, texts):

        vectors = self.model.encode(
            texts,
            normalize_embeddings=True
        )

        return vectors.tolist()

    def get_dimension(self):

        return self.model.get_sentence_embedding_dimension()
