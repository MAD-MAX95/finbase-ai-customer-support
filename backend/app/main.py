from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import chat, documents, health

app = FastAPI(
    title="FinBase Customer Support API",
    description="RAG-powered financial customer support assistant",
    version="1.0.0"
)

# React development server. Add your deployed frontend origin when deploying.
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(health.router, prefix="/api")
app.include_router(chat.router, prefix="/api")
app.include_router(documents.router, prefix="/api")


@app.get("/")
def root():
    return {
        "message": "Welcome to the FinBase Customer Support API",
        "docs": "/docs"
    }
