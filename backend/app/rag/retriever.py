import numpy as np

from app.rag.vector_store import load_vector_store
from app.rag.embedding import load_embedding_model


class Retriever:

    def __init__(self):
        self.model = load_embedding_model()
        self.index, self.chunks = load_vector_store()

    def retrieve(self, query, top_k=5):

        query_embedding = self.model.encode(
            [query],
            convert_to_numpy=True,
            normalize_embeddings=True
        )

        query_embedding = query_embedding.astype("float32")

        scores, indices = self.index.search(
            query_embedding,
            top_k
        )

        results = []

        for score, index in zip(scores[0], indices[0]):

            if index == -1:
                continue

            chunk = self.chunks[index]

            results.append({
                "content": chunk["content"],
                "metadata": chunk["metadata"],
                "score": float(score)
            })

        return results