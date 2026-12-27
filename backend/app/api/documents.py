from pathlib import Path

from fastapi import APIRouter

router = APIRouter(tags=["Documents"])

# Expected location: backend/data/documents/
DOCUMENTS_DIR = Path(__file__).resolve().parents[2] / "data" / "documents"


@router.get("/documents")
def list_documents():
    if not DOCUMENTS_DIR.exists():
        return {"documents": [], "total": 0}

    documents = sorted(
        path.name for path in DOCUMENTS_DIR.glob("*.pdf") if path.is_file()
    )

    return {
        "documents": documents,
        "total": len(documents)
    }
