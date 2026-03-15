# AI Knowledge Assistant (RAG System)

A Retrieval-Augmented Generation (RAG) system that answers questions
from PDF documents using semantic search and a large language model.

The system retrieves the most relevant document chunks using vector
similarity and generates answers using the Gemini API.

------------------------------------------------------------------------

## Architecture

User Question\
↓\
Embedding Model (sentence-transformers/all-MiniLM-L6-v2)\
↓\
Vector Search (FAISS)\
↓\
Retrieve Top Documents\
↓\
Prompt Construction\
↓\
Gemini LLM\
↓\
Generated Answer

------------------------------------------------------------------------

## Project Structure

AI-knowledge-assistant │ ├── app │ ├── main.py \# FastAPI application │
├── rag_pipeline.py \# RAG logic and LLM interaction │ ├── retrieval.py
\# Vector search using FAISS │ └── embeddings.py \# PDF loading,
chunking, embeddings │ ├── data \# PDF documents for knowledge base ├──
vectorstore \# FAISS vector index ├── Dockerfile \# Containerization ├──
requirements.txt \# Dependencies └── README.md

------------------------------------------------------------------------

## Technologies Used

-   FastAPI -- API framework
-   LangChain -- document processing pipeline
-   FAISS -- vector similarity search
-   sentence-transformers/all-MiniLM-L6-v2 -- embedding model
-   Gemini API -- LLM response generation
-   Docker -- containerization

------------------------------------------------------------------------

## Installation

### Clone the Repository

git clone https://github.com/ShubhamGoel26/ai-knowledge-assistant.git cd
ai-knowledge-assistant

### Create Virtual Environment

python -m venv .venv source .venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

------------------------------------------------------------------------

## Environment Variables

Create a `.env` file in the root directory:

GEMINI_API_KEY=your_api_key_here

This key is used to access the Gemini API.

------------------------------------------------------------------------

## Running the Application

uvicorn app.main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

------------------------------------------------------------------------

## API Usage

### Endpoint

POST /ask

### Request Body

{ "text": "What is the theme of Animal Farm?" }

### Example Response

{ "answer": "The theme of Animal Farm explores political power and
corruption." }

------------------------------------------------------------------------

## Document Processing Pipeline

1.  Load PDF documents
2.  Split documents into chunks
3.  Generate embeddings
4.  Store embeddings in FAISS
5.  Retrieve top relevant chunks
6.  Send context to LLM
7.  Generate answer

------------------------------------------------------------------------

## Docker Deployment

Build image:

docker build -t ai-knowledge-assistant .

Run container:

docker run -p 8000:8000 ai-knowledge-assistant

------------------------------------------------------------------------

## Logging

All queries and generated responses are logged in:

RAG.log

------------------------------------------------------------------------

## Future Improvements

-   Persistent FAISS index loading
-   Streaming LLM responses
-   Web UI for interacting with the assistant
-   Support for multiple document formats
-   Query caching

------------------------------------------------------------------------

## Author

Shubham Goel\
Machine Learning \| AI Systems \| MLOps
