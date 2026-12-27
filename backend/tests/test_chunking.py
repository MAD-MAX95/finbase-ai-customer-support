import re

from app.rag.ingestion import load_documents
from app.rag.chunking import create_chunks


def main():

    # Load all PDF documents
    documents = load_documents()

    # Create chunks
    chunks = create_chunks(documents)

    print("\n" + "=" * 60)
    print("CHUNKING COMPLETED")
    print("=" * 60)

    print("Total documents:", len(documents))
    print("Total chunks:", len(chunks))

    # Show three normal chunk samples
    print("\nNORMAL CHUNK SAMPLES")

    normal_count = 0

    for chunk in chunks:

        content = chunk["content"]

        if not re.search(r"\bQ\d+\s*:", content):

            print("\n" + "=" * 60)
            print("Chunk ID:", chunk["chunk_id"])
            print("Metadata:", chunk["metadata"])
            print("\nContent:")
            print(content)
            print("\nCharacter Count:", len(content))

            normal_count += 1

            if normal_count == 3:
                break

    # Show three FAQ chunk samples
    print("\n\nFAQ CHUNK SAMPLES")

    faq_count = 0
    multiple_question_chunks = 0

    for chunk in chunks:

        content = chunk["content"]

        question_ids = re.findall(r"\bQ\d+\s*:", content)

        if question_ids:

            if len(question_ids) > 1:
                multiple_question_chunks += 1

            print("\n" + "=" * 60)
            print("Chunk ID:", chunk["chunk_id"])
            print("Metadata:", chunk["metadata"])
            print("Question IDs:", question_ids)
            print("\nContent:")
            print(content)
            print("\nCharacter Count:", len(content))

            faq_count += 1

            if faq_count == 3:
                break

    # Count all FAQ chunks and detect multiple question IDs
    total_faq_chunks = 0
    total_multiple_question_chunks = 0

    for chunk in chunks:

        question_ids = re.findall(
            r"\bQ\d+\s*:",
            chunk["content"]
        )

        if question_ids:
            total_faq_chunks += 1

            if len(question_ids) > 1:
                total_multiple_question_chunks += 1

    # Show FAQ validation results
    print("\n\nFAQ VALIDATION")
    print("=" * 60)

    print("Total FAQ chunks:", total_faq_chunks)

    print(
        "Chunks containing multiple question IDs:",
        total_multiple_question_chunks
    )

    if total_multiple_question_chunks == 0:
        print("Result: No chunks contain multiple FAQ question IDs.")
    else:
        print("Result: Some chunks contain multiple FAQ question IDs.")

    # Show chunk distribution
    print("\n\nCHUNK DISTRIBUTION")
    print("=" * 60)

    distribution = {}

    for chunk in chunks:

        filename = chunk["metadata"]["filename"]

        distribution[filename] = distribution.get(filename, 0) + 1

    for filename, count in distribution.items():
        print(f"{filename}: {count}")

    print("\nTotal:", sum(distribution.values()))


if __name__ == "__main__":
    main()