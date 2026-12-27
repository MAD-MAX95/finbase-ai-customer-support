from app.rag.retriever import Retriever

retriever = Retriever()

questions = [
    "What is the minimum balance required for a savings account?",
    "How long does a failed UPI transaction take to get refunded?",
    "What documents are required for KYC verification?",
    "What is the interest rate on FinBase cryptocurrency savings?"
]

for question in questions:
    print("\n" + "=" * 70)
    print("QUESTION:", question)
    print("=" * 70)

    results = retriever.retrieve(question, top_k=3)

    for i, doc in enumerate(results):
        metadata = doc["metadata"]

        print(f"\nRank: {i + 1}")
        print(f"Score: {doc['score']:.4f}")
        print(f"Document: {metadata.get('filename')}")
        print(f"Section: {metadata.get('section_title')}")
        print(f"Content: {doc['content'][:250]}")