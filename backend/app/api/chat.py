import logging

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.services.chat_service import chat_service


router = APIRouter(tags=["Chat"])

logger = logging.getLogger(__name__)


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=2,
        max_length=1000
    )


class SourceResponse(BaseModel):
    document: str | None = None
    section: str | None = None
    page: int | None = None
    relevance_score: float | None = None
    content: str | None = None


class ChatResponse(BaseModel):
    question: str
    answer: str
    sources: list[SourceResponse]


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    question = request.question.strip()

    if len(question) < 2:
        raise HTTPException(
            status_code=422,
            detail="Please enter a valid question."
        )

    try:
        result = chat_service.ask(question)
        return result

    except Exception:
        logger.exception("Chat API request failed")

        raise HTTPException(
            status_code=503,
            detail="The assistant is temporarily unavailable. Please try again."
        )