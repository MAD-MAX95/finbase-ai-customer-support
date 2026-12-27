import os
import json
import faiss
import numpy as np


VECTOR_DB_PATH = "vector_db"
INDEX_PATH = os.path.join(VECTOR_DB_PATH, "faiss.index")
METADATA_PATH = os.path.join(VECTOR_DB_PATH, "chunks.json")


def create_vector_store(embeddings, chunks):

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings.astype("float32"))

    os.makedirs(VECTOR_DB_PATH, exist_ok=True)

    faiss.write_index(index, INDEX_PATH)

    with open(METADATA_PATH, "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    print("\nFAISS VECTOR DATABASE CREATED")
    print("--------------------------------")
    print("Total vectors:", index.ntotal)
    print("Vector dimensions:", dimension)
    print("Index saved:", INDEX_PATH)
    print("Metadata saved:", METADATA_PATH)


def load_vector_store():

    index = faiss.read_index(INDEX_PATH)

    with open(METADATA_PATH, "r", encoding="utf-8") as file:
        chunks = json.load(file)

    return index, chunks