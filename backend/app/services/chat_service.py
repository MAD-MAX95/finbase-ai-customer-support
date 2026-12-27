from app.rag.pipeline import RAGPipeline


class ChatService:
    def __init__(self):
        # Load the embedding model, FAISS index, and LLM client once.
        self.pipeline = RAGPipeline()

    def ask(self, question: str):
        return self.pipeline.generate_answer(question)


# Shared service instance so the model is not reloaded for every request.
chat_service = ChatService()
