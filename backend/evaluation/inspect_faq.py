import re
from app.rag.retriever import Retriever

retriever = Retriever()

search_patterns = {
    "Credit Card": {
        "file": "credit_cards.pdf",
        "pattern": r"lost|lose|freeze|block|stolen|hotlist"
    },
    "KYC": {
        "file": "kyc_security.pdf",
        "pattern": r"document|KYC|identity|address proof"
    },
    "Personal Loan": {
        "file": "personal_loan.pdf",
        "pattern": r"eligib|age|income|salary|credit score"
    }
}

print("\n========== FAQ QUESTION INSPECTION ==========\n")

for category, config in search_patterns.items():

    print("\n" + "=" * 70)
    print(f"CATEGORY: {category}")
    print("=" * 70)

    count = 0

    for chunk in retriever.chunks:

        metadata = chunk["metadata"]

        if metadata.get("filename") != config["file"]:
            continue

        content = chunk["content"]

        question_lines = [
            line.strip()
            for line in content.splitlines()
            if re.match(r"^\s*Q\d+\s*:", line)
        ]

        matching_questions = [
            question for question in question_lines
            if re.search(
                config["pattern"],
                question,
                re.IGNORECASE
            )
        ]

        if matching_questions:

            count += 1

            print(f"\nPage: {metadata.get('page')}")
            print(f"Section: {metadata.get('section_title')}")

            for question in matching_questions:
                print(f"Question: {question}")

            print("Answer:")
            print(content[:700])

    print(f"\nTotal matching FAQ chunks: {count}")

print("\n========== INSPECTION COMPLETE ==========\n")