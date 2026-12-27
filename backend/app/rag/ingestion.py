import pymupdf
import os

from app.rag.preprocessing import (
    preprocess_text,
    extract_metadata,
    detect_sections
)


DOCUMENTS_PATH = "data/documents"


def extract_pdf(file_path):

    pages = []

    with pymupdf.open(file_path) as document:

        for page_number in range(len(document)):

            page = document.load_page(page_number)

            raw_text = page.get_text("text")

            if isinstance(raw_text, str) and raw_text.strip():

                cleaned_text = preprocess_text(raw_text)

                pages.append({
                    "page": page_number + 1,
                    "raw_content": raw_text,
                    "content": cleaned_text
                })

    return pages

def load_documents():

    documents = []

    for filename in os.listdir(DOCUMENTS_PATH):

        if filename.lower().endswith(".pdf"):

            file_path = os.path.join(
                DOCUMENTS_PATH,
                filename
            )

            pages = extract_pdf(file_path)

            metadata = extract_metadata(
                pages[0]["raw_content"]
            ) if pages else {}

            full_text = "\n".join(
                page["content"] for page in pages
            )

            sections = detect_sections(full_text)

            documents.append({

                "filename": filename,

                "metadata": metadata,

                "sections": sections,

                "pages": pages

            })

            print(f"Processed: {filename}")
            print(f"Pages extracted: {len(pages)}")
            print(f"Sections detected: {len(sections)}")

    return documents


if __name__ == "__main__":

    data = load_documents()

    total_pages = sum(
        len(document["pages"])
        for document in data
    )

    print("\nPreprocessing completed.")

    print(f"Total documents: {len(data)}")
    print(f"Total pages: {total_pages}")

    print("\nMETADATA SAMPLE")

    for document in data[:2]:

        print("\n", document["filename"])
        print(document["metadata"])

    print("\nCURRENCY NORMALIZATION SAMPLE")

    for document in data:

        if document["filename"] == "personal_loan.pdf":

            print(
                document["pages"][1]["content"][:1500]
            )