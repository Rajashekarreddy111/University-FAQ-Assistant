# University-FAQ-Assistant
Overview

The University FAQ Assistant is an AI-powered chatbot designed to answer student queries related to course catalogs, academic regulations, and campus policies.
It leverages Retrieval-Augmented Generation (RAG) to produce accurate, document-grounded responses, significantly reducing response time and operational costs compared to traditional helpdesks.

Problem Statement

Universities handle thousands of repetitive student queries regarding:

Course structures and credits

Examination and grading rules

Attendance and promotion policies

Fee structures and deadlines

Campus services and facilities

Manual handling is time-consuming, expensive, and inconsistent.

Solution

This project implements a context-aware FAQ chatbot that:

Processes and compresses official university documents

Indexes them using semantic embeddings

Retrieves the most relevant sections for each query

Generates answers strictly from authorized university content

Key Features

Course catalog question answering

Academic policy and regulation lookup

Campus service information retrieval

Fast semantic search using vector databases

Hallucination prevention via context restriction

Easy document updates without model retraining

Source-grounded responses

System Architecture
User Query
   ↓
Query Embedding
   ↓
Vector Database (FAISS)
   ↓
Top-k Relevant Document Chunks
   ↓
LLM (Context-Grounded Generation)
   ↓
Chatbot Response

Technology Stack
Backend

Python 3.10+

FastAPI

AI / NLP

Large Language Model (GPT / LLaMA / Mistral)

Sentence-Transformers or OpenAI Embeddings

Vector Database

FAISS (local)

Chroma or Pinecone (optional)

Frontend

React.js or simple HTML/CSS chat interface

Deployment

Docker

Cloud or on-premise server

Project Structure
university-faq-assistant/
│
├── data/
│   ├── raw_docs/            # Original university documents
│   ├── processed_docs/      # Cleaned and chunked text
│
├── embeddings/
│   └── faiss_index/         # Stored vector index
│
├── backend/
│   ├── app.py               # FastAPI entry point
│   ├── rag_pipeline.py      # Retrieval + generation logic
│   ├── ingest.py            # Document ingestion & indexing
│   ├── config.py
│
├── frontend/
│   └── chat_ui/             # Chat interface
│
├── requirements.txt
├── Dockerfile
├── README.md
└── evaluation.md

Installation
1. Clone the Repository
git clone https://github.com/your-username/university-faq-assistant.git
cd university-faq-assistant

2. Create Virtual Environment
python -m venv venv
source venv/bin/activate     # Linux / macOS
venv\Scripts\activate        # Windows

3. Install Dependencies
pip install -r requirements.txt

Document Ingestion

Place official university PDFs or HTML files in:

data/raw_docs/


Run the ingestion script:

python backend/ingest.py


This process:

Extracts and cleans text

Splits documents into semantic chunks

Generates embeddings

Stores vectors in FAISS

Running the Application
Start Backend Server
uvicorn backend.app:app --reload

API Documentation
http://127.0.0.1:8000/docs

Sample Queries

What is the minimum attendance required to appear for exams?

How many credits are required to graduate?

What is the fee payment deadline for this semester?

Explain the university grading system.

Accuracy and Safety

Answers are generated only from retrieved documents

Explicit fallback if information is not found

No external assumptions or hallucinations

Document version control supported

Cost Optimization

One-time embedding computation

Lightweight models for inference

Short context windows

FAQ response caching

Evaluation Metrics

Response latency

Policy-match accuracy

Hallucination rate

User satisfaction

Future Enhancements

Multilingual support

Voice-based interaction

Admin dashboard for document updates

Analytics and query tracking

Feedback-based answer improvement

Use Cases

University and college helpdesks

Academic advising systems

Admissions and enrollment support

Internal staff policy lookup

License

This project is licensed under the MIT License.

Disclaimer

This chatbot is an informational tool only.
Official university circulars and notifications take precedence over chatbot responses.
