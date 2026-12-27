import numpy as np
import faiss

from fastembed import TextEmbedding
from app.rag.vector_store import load_vector_store


MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class Retriever:

    def __init__(self):
        self.model = TextEmbedding(
            model_name=MODEL_NAME,
            threads=1
        )

        self.index, self.chunks = load_vector_store()

    def retrieve(self, query, top_k=5):

        embeddings = list(self.model.embed([query]))

        query_embedding = np.asarray(
            embeddings[0],
            dtype="float32"
        ).reshape(1, -1)

        # Normalize query vector for cosine similarity
        faiss.normalize_L2(query_embedding)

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