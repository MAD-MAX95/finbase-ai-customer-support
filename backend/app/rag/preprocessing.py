import re
import unicodedata


def clean_text(text):

    text = unicodedata.normalize("NFKC", text)

    text = text.replace("\x00", "")

    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)

    text = re.sub(r"[ \t]+", " ", text)

    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def normalize_currency(text):

    text = re.sub(
        r"(?<![A-Za-z])I(?=\s?\d)",
        "₹",
        text
    )

    return text


def extract_metadata(text):

    metadata = {}

    patterns = {
        "document_code": r"Document Code:\s*(.+)",
        "effective_date": r"Effective Date:\s*(.+)",
        "issuing_authority": r"Issuing Authority:\s*(.+)",
        "classification": r"Classification:\s*(.+)"
    }

    for key, pattern in patterns.items():

        match = re.search(pattern, text)

        if match:
            metadata[key] = match.group(1).strip()

    return metadata


def detect_sections(text):

    sections = []

    pattern = r"(?m)^Section\s+([^:\n]+):\s*(.+)$"

    matches = re.finditer(pattern, text)

    for match in matches:

        sections.append({
            "section_number": match.group(1).strip(),
            "section_title": match.group(2).strip()
        })

    return sections


def preprocess_text(text):

    text = clean_text(text)

    text = normalize_currency(text)

    return text