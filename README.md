# H.A.V.E Medicine RAG

An independent Medicine Retrieval-Augmented Generation (RAG) service designed to provide medicine-related information for the H.A.V.E project.

## Project Overview

This project builds a retrieval system over a structured medicine knowledge base.

It uses semantic embeddings and ChromaDB to retrieve relevant medicine information based on user queries.

The RAG service is developed independently and will later expose an API for integration with the main H.A.V.E backend.

## Tech Stack

- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- ChromaDB
- Pytest
- FastAPI (planned)

## Project Structure

```text
HAVE-Medicine-RAG/
├── data/
│   ├── medicines/
│   └── evaluation/
├── src/
│   ├── ingestion/
│   ├── embeddings/
│   ├── vector_store/
│   └── retrieval/
├── tests/
├── requirements.txt
└── README.md
```

## Current Progress

- [x] Medicine knowledge base (25 medicines)
- [x] Data loading and chunking
- [x] Embeddings generation
- [x] ChromaDB vector storage
- [x] Ingestion pipeline
- [x] Unit tests for implemented components
- [ ] Semantic retrieval
- [ ] Retrieval evaluation
- [ ] Hybrid search + Reranking (Semantic + BM25)
- [ ] Context building
- [ ] LLM integration
- [ ] RAG evaluation
- [ ] FastAPI endpoint

## Installation

Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
cd HAVE-Medicine-RAG
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Ingestion

```bash
python -m src.ingestion.ingest
```

This process:
1. Loads medicine records from Markdown.
2. Splits them into medicine-level chunks.
3. Generates embeddings using Sentence Transformers.
4. Stores documents, metadata, and embeddings in ChromaDB.

## Run Tests

```bash
python -m pytest tests/ -v
```

## Important Notes

- The medicine knowledge base currently contains 25 medicine records.
- ChromaDB data is generated locally and is not committed to Git.
- The system is designed for medicine information retrieval, not autonomous diagnosis or prescribing.
- Live stock, prices, and final medicine eligibility remain the responsibility of the main H.A.V.E backend.

