# RAG API

A Retrieval-Augmented Generation (RAG) MVP application that answers questions using a custom knowledge base. The application retrieves relevant document chunks and provides them as context to an LLM to generate grounded responses.

## Tech Stack

- Python
- FastAPI
- ChromaDB
- Ollama
- Nomic Embed Text — embedding model
- Qwen 2.5 — generation model

## Features

- Document ingestion and chunking
- Vector embedding and persistent storage
- Semantic similarity search
- Context-based response generation
- Layered architecture with separation of concerns

## Getting Started

### Prerequisites

- Python 3.13
- Ollama

### Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Download the required models:

```bash
ollama pull nomic-embed-text
ollama pull qwen2.5:0.5b
```

Create a `data/profile.txt` file containing the knowledge base content.

Build the knowledge base:

```bash
python -m scripts.build_knowledge_base
```

Start the API:

```bash
uvicorn main:app --reload
```

Access the API documentation at:

http://localhost:8000/docs


## Acknowledgments

Initially developed following a NextWork RAG tutorial and subsequently refactored into a layered architecture.