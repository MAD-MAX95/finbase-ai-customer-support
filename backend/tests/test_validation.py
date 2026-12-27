from app.rag.retriever import Retriever

retriever = Retriever()

questions = [
    "What is the minimum balance required for a savings account?",
    "How long does a failed UPI transaction take to get refunded?",
    "What documents are required for KYC verification?",
    "What is the interest rate on FinBase cryptocurrency savings?"
]

MIN_RELEVANCE_SCORE = 0.65

for question in questions:
    docs = retriever.retrieve(question, top_k=5)

    if not docs or docs[0]["score"] < MIN_RELEVANCE_SCORE:
        answer = "I could not find this information in the provided knowledge base."
    else:
        answer = "Sufficient retrieval similarity. Continue to evidence validation."

    print("\nQuestion:", question)
    print("Top score:", round(docs[0]["score"], 4) if docs else "No results")
    print("Decision:", answer)