from app.rag.retriever import Retriever
from app.rag.llm import GeminiLLM
from app.core.prompts import SYSTEM_PROMPT, RAG_PROMPT_TEMPLATE


class RAGPipeline:

    def __init__(self):
        self.retriever = Retriever()
        self.llm = GeminiLLM()

    def generate_answer(self, question):

        retrieved_docs = self.retriever.retrieve(
            query=question,
            top_k=5
        )

        min_relevance_score = 0.65

        if not retrieved_docs or retrieved_docs[0]["score"] < min_relevance_score:
            return {
                "question": question,
                "answer": "I could not find this information in the provided knowledge base.",
                "sources": []
            }

        # Remove duplicate content
        unique_docs = []
        seen_content = set()

        for doc in retrieved_docs:
            content = doc["content"].strip()

            if content not in seen_content:
                seen_content.add(content)
                unique_docs.append(doc)

        # Prepare context
        context_parts = []

        for index, doc in enumerate(unique_docs):

            metadata = doc["metadata"]

            source = f"""
Source {index + 1}
Document: {metadata.get('filename')}
Section: {metadata.get('section_title')}
Page: {metadata.get('page')}

Content:
{doc['content']}
"""

            context_parts.append(source)

        context = "\n\n".join(context_parts)

        # Build prompt
        prompt = RAG_PROMPT_TEMPLATE.format(
            system_prompt=SYSTEM_PROMPT,
            context=context,
            question=question
        )

        # Generate answer
        answer = self.llm.generate_response(prompt)

        # Prepare sources
        sources = []

        for doc in unique_docs:

            metadata = doc["metadata"]

            sources.append({
                "document": metadata.get("filename"),
                "section": metadata.get("section_title"),
                "page": metadata.get("page"),
                "relevance_score": doc["score"],
                "content": doc["content"]
            })

        return {
            "question": question,
            "answer": answer,
            "sources": sources
        }
