import re
from langchain_text_splitters import RecursiveCharacterTextSplitter


text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=900,
    chunk_overlap=150,
    separators=["\n\n", "\n", ". ", " ", ""],
    length_function=len
)


def split_into_sections(pages):
    sections = []

    current_section_number = "General"
    current_section_title = "General Information"

    for page_data in pages:
        page_number = page_data["page"]
        content = page_data["content"]

        lines = content.split("\n")
        current_content = []

        for line in lines:
            line = line.strip()

            if not line:
                continue

            match = re.match(
                r"^\s*Section\s+(\d+)\s*:\s*(.+?)\s*$",
                line,
                re.IGNORECASE
            )

            if match:
                if current_content:
                    sections.append({
                        "section_number": current_section_number,
                        "section_title": current_section_title,
                        "page": page_number,
                        "content": "\n".join(current_content)
                    })

                current_section_number = match.group(1)
                current_section_title = match.group(2)
                current_content = []

            elif not re.match(
                r"^\s*Table of Contents\s*$",
                line,
                re.IGNORECASE
            ):
                current_content.append(line)

        if current_content:
            sections.append({
                "section_number": current_section_number,
                "section_title": current_section_title,
                "page": page_number,
                "content": "\n".join(current_content)
            })

    return sections

def split_faq_entries(content):
    """
    Splits FAQ content using question IDs such as Q001, Q002, Q003.
    Each question and its answer are kept together where possible.
    """

    pattern = r"(?m)^\s*Q\d+\s*:"
    matches = list(re.finditer(pattern, content))

    if not matches:
        return None

    entries = []

    # Keep any text appearing before the first FAQ question.
    preamble = content[:matches[0].start()].strip()

    if preamble:
        entries.append(preamble)

    for i, match in enumerate(matches):
        start = match.start()

        if i + 1 < len(matches):
            end = matches[i + 1].start()
        else:
            end = len(content)

        entry = content[start:end].strip()

        if entry:
            entries.append(entry)

    return entries


def create_chunks(documents):
    all_chunks = []

    for document in documents:

        filename = document["filename"]
        metadata = document.get("metadata", {})
        pages = document["pages"]

        # Extract the document title.
        document_title = filename.replace(".pdf", "").replace("_", " ").title()

        # Detect sections from the document pages.
        sections = split_into_sections(pages)

        for section in sections:

            # Check whether the section contains FAQ entries.
            faq_entries = split_faq_entries(section["content"])

            if faq_entries:
                content_units = faq_entries
            else:
                content_units = [section["content"]]

            for content_unit in content_units:

                # Split large content into smaller chunks.
                text_chunks = text_splitter.split_text(content_unit)

                for index, chunk_text in enumerate(text_chunks):

                    if not chunk_text.strip():
                        continue

                    chunk = {
                        "chunk_id": f"chunk_{len(all_chunks):04d}",
                        "content": chunk_text,
                        "metadata": {
                            "document_name": document_title,
                            "filename": filename,
                            "document_code": metadata.get("document_code"),
                            "effective_date": metadata.get("effective_date"),
                            "section_number": section["section_number"],
                            "section_title": section["section_title"],
                            "page": section["page"],
                            "chunk_index": index
                        }
                    }

                    all_chunks.append(chunk)

    return all_chunks