import json
from pathlib import Path

from app.rag.retriever import Retriever


BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "dataset.json", "r", encoding="utf-8") as file:
    dataset = json.load(file)


retriever = Retriever()

TOP_K = 5

print("\n========== PASSAGE LEVEL RETRIEVAL ANALYSIS ==========\n")


for test in dataset:

    print("\n" + "=" * 70)

    print(f"Test ID: {test['id']}")
    print(f"Question: {test['question']}")

    results = retriever.retrieve(
        query=test["question"],
        top_k=TOP_K
    )

    for rank, result in enumerate(results, start=1):

        metadata = result["metadata"]

        print(f"\nRank: {rank}")
        print(f"Document: {metadata.get('filename')}")
        print(f"Section: {metadata.get('section_title')}")
        print(f"Page: {metadata.get('page')}")
        print(f"Score: {result['score']:.4f}")

        print("Retrieved Content:")
        print(result["content"][:500])

    print("\n" + "=" * 70)