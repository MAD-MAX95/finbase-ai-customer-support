import numpy as np

from app.rag.vector_store import create_vector_store
from app.rag.embedding import (
    load_embedding_model,
    load_documents,
    create_chunks,
    fix_oversized_chunks,
    generate_embeddings
)


documents = load_documents()

chunks = create_chunks(documents)

model = load_embedding_model()

chunks = fix_oversized_chunks(chunks, model)

embeddings = generate_embeddings(chunks, model)

create_vector_store(embeddings, chunks)