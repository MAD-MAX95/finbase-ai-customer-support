# FinBase AI – Intelligent FinTech Customer Support Assistant

An AI-powered customer support chatbot that answers FinTech-related questions using Retrieval-Augmented Generation (RAG). It retrieves relevant information from a financial knowledge base and generates context-grounded responses with source references.

## Overview

FinBase AI helps users find information about banking products and services through a conversational interface.

The assistant uses a RAG pipeline to retrieve relevant passages from financial documents before generating answers. If the required information is not available in the knowledge base, it provides a clear fallback response rather than inventing financial information.

## Key Features

- Retrieval-Augmented Generation (RAG).
- Semantic search using Sentence Transformers.
- FAISS vector similarity search.
- Gemini-powered response generation.
- Source references with document names, sections, and page numbers.
- Knowledge-base-grounded answers.
- Fallback response for unsupported questions.
- FastAPI backend and React frontend.
- Interactive chatbot interface.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, JavaScript, CSS |
| Backend | Python, FastAPI |
| PDF Processing | PyMuPDF |
| Text Chunking | LangChain Text Splitters |
| Embedding Model | all-MiniLM-L6-v2 |
| Vector Database | FAISS |
| LLM | Google Gemini |
| API Documentation | Swagger UI |

## Knowledge Base

The application uses six financial knowledge-base documents:

1. Credit Cards
2. Fixed Deposits
3. KYC and Security
4. UPI and Payments
5. Personal Loans
6. Savings Accounts

## System Architecture

```text
                 USER
                   |
                   v
          React Chat Interface
                   |
                   v
              FastAPI
                   |
                   v
             RAG Pipeline
                   |
          +--------+--------+
          |                 |
          v                 v
    User Query        FAISS Vector DB
                            |
                            v
                   Relevant Documents
                            |
                            v
                     Context Builder
                            |
                            v
                      Gemini LLM
                            |
                            v
                    Generated Answer
                            |
                            v
                 Answer + Source References
                            |
                            v
                  React Chat Interface
```

## Project Structure

```text
fintech-customer-support/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── rag/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── data/
│   │   └── documents/
│   ├── evaluation/
│   ├── vector_db/
│   ├── requirements.txt
│   └── .env.example
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later
- Node.js and npm
- Google Gemini API key

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd fintech-customer-support
```

### 2. Backend Setup

Open a terminal:

```bash
cd backend
python -m venv venv
```

Activate the virtual environment on Windows:

```powershell
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_configured_gemini_model
```

Replace the placeholder values with your own configuration.

Never commit your API key to GitHub.

### 4. Start the Backend

From the backend directory:

```bash
python -m uvicorn app.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

### 5. Frontend Setup

Open a second terminal:

```bash
cd frontend
npm install
npm run dev
```

Frontend URL:

```text
http://localhost:5173
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/chat` | Submit a question and receive an AI-generated answer |
| GET | `/api/health` | Check backend health |
| GET | `/api/documents` | Retrieve available knowledge-base documents |

## RAG Workflow

1. **Document Ingestion:** Extract text from financial PDF documents.
2. **Preprocessing:** Clean and normalize extracted text.
3. **Chunking:** Split documents into smaller meaningful sections.
4. **Embedding Generation:** Convert text chunks into numerical vectors.
5. **Vector Storage:** Store normalized embeddings in FAISS.
6. **Retrieval:** Retrieve relevant passages for the user's question.
7. **Context Construction:** Prepare retrieved passages as context.
8. **LLM Generation:** Generate an answer using Google Gemini.
9. **Source Attribution:** Return document and page references with the answer.

## Example Questions

- What is the minimum balance requirement for a FinBase Digital Savings Account?
- What is the refund timeline for failed UPI transactions?
- What should I do if my credit card is lost?
- What documents are required for KYC verification?
- What are the eligibility requirements for a FinBase personal loan?

## Limitations

- Responses depend on the information available in the provided knowledge base.
- The assistant does not access live banking systems or customer account information.
- LLM responses may occasionally require verification against the original source documents.
- The application is a demonstration project and does not provide actual banking or financial services.

## Future Improvements

- Conversation memory.
- Hybrid search and reranking.
- Streaming responses.
- Improved retrieval evaluation.
- Automated testing and monitoring.
- Cloud deployment.

## License

This project was developed as a FinTech AI customer-support assignment.