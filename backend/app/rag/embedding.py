from sentence_transformers import SentenceTransformer
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.rag.ingestion import load_documents
from app.rag.chunking import create_chunks
import os
import json
import numpy as np

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def load_embedding_model():
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer(MODEL_NAME)
    return model


def generate_embeddings(chunks, model):
    texts = [chunk["content"] for chunk in chunks]

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    print("\nEMBEDDING GENERATION")
    print("--------------------")
    print("Total embeddings:", len(embeddings))
    print("Embedding dimensions:", embeddings.shape[1])
    print("Embedding matrix shape:", embeddings.shape)
    print("Normalized:", np.allclose(
        np.linalg.norm(embeddings, axis=1),
        1.0,
        atol=1e-5
    ))

    return embeddings


def check_token_lengths(chunks, model):
    tokenizer = model.tokenizer
    max_length = model.max_seq_length

    token_lengths = []

    for chunk in chunks:
        tokens = tokenizer(
            chunk["content"],
            truncation=False
        )["input_ids"]

        token_lengths.append(len(tokens))

    total_chunks = len(token_lengths)
    exceeding_chunks = sum(length > max_length for length in token_lengths)

    print("\nTOKEN LENGTH ANALYSIS")
    print("---------------------")
    print("Total chunks:", total_chunks)
    print("Model maximum sequence length:", max_length)
    print("Shortest chunk:", min(token_lengths))
    print("Longest chunk:", max(token_lengths))
    print("Average token length:", round(sum(token_lengths) / total_chunks, 2))
    print("Chunks exceeding model limit:", exceeding_chunks)

    return token_lengths

def fix_oversized_chunks(chunks, model):
    tokenizer = model.tokenizer

    splitter = RecursiveCharacterTextSplitter.from_huggingface_tokenizer(
        tokenizer,
        chunk_size=220,
        chunk_overlap=30,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    updated_chunks = []

    for chunk in chunks:
        tokens = tokenizer(
            chunk["content"],
            truncation=False
        )["input_ids"]

        if len(tokens) <= model.max_seq_length:
            updated_chunks.append(chunk)
            continue

        smaller_chunks = splitter.split_text(chunk["content"])

        for index, text in enumerate(smaller_chunks):
            new_chunk = {
                "content": text,
                "metadata": chunk["metadata"].copy()
            }

            new_chunk["metadata"]["chunk_index"] = index
            updated_chunks.append(new_chunk)

    for index, chunk in enumerate(updated_chunks):
        chunk["chunk_id"] = f"chunk_{index:04d}"

    return updated_chunks


if __name__ == "__main__":
    documents = load_documents()
    chunks = create_chunks(documents)

    model = load_embedding_model()

    chunks = fix_oversized_chunks(chunks, model)

    token_lengths = check_token_lengths(chunks, model)

    if max(token_lengths) > model.max_seq_length:
        raise ValueError("Some chunks exceed the model token limit.")

    embeddings = generate_embeddings(chunks, model)

    os.makedirs("vector_db", exist_ok=True)

    np.save("vector_db/embeddings.npy", embeddings)

    with open("vector_db/chunks.json", "w", encoding="utf-8") as file:
        json.dump(chunks, file, ensure_ascii=False, indent=4)

    print("\nEmbeddings and chunks saved successfully.")