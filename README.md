# H.A.V.E. Medicine Retrieval Engine

An independent medicine retrieval engine developed for the H.A.V.E. project.

## Project Overview

This project implements a retrieval system over a structured medicine knowledge base containing 25 medicine records.

It combines semantic search and lexical retrieval to identify medicine records relevant to a given user query.

The retrieval pipeline uses Dense Retrieval, BM25, Reciprocal Rank Fusion (RRF), and optional Cross-Encoder Reranking.

The system currently focuses on retrieving relevant medicine information and returning medicine records. LLM-based response generation is not part of the current implementation.

The service is developed independently and is intended for future integration with the main H.A.V.E. backend.

## Tech Stack

- Python
- Sentence Transformers
- all-MiniLM-L6-v2
- ChromaDB
- BM25 (rank-bm25)
- Reciprocal Rank Fusion (RRF)
- Cross-Encoder Reranking
- Pytest

## Retrieval Pipeline

1. **Knowledge Base:** Structured medicine records stored in Markdown.
2. **Chunking:** Splits the knowledge base into medicine-level documents with metadata.
3. **Embeddings:** Generates dense vector representations using Sentence Transformers.
4. **Vector Storage:** Stores documents, embeddings, and metadata in ChromaDB.
5. **Dense Retrieval:** Retrieves semantically relevant medicine records.
6. **Lexical Retrieval:** Uses BM25 to retrieve records based on keyword relevance.
7. **Hybrid Retrieval:** Combines Dense and BM25 results using Reciprocal Rank Fusion.
8. **Reranking:** Optionally reranks retrieved results using a Cross-Encoder.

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
│   ├── retrieval/
│   └── evaluation/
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
- [x] Dense semantic retrieval
- [x] BM25 lexical retrieval
- [x] Hybrid search using RRF
- [x] Optional Cross-Encoder reranking
- [x] Retrieval evaluation
- [ ] Further retrieval evaluation and error analysis
- [ ] Main H.A.V.E. backend integration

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

## Run Retrieval Evaluation

```bash
python -m src.evaluation.evaluate_all
```

This evaluates the implemented retrieval approaches against the evaluation datasets.

## Important Notes

- The knowledge base currently contains 25 medicine records.
- ChromaDB data is generated locally and is not committed to Git.
- The system focuses on medicine information retrieval, not autonomous diagnosis or prescribing.
- Retrieved medicines are informational retrieval results and do not establish clinical suitability or sale eligibility.
- Live stock, prices, contraindications, interactions, and final medicine eligibility remain the responsibility of the main H.A.V.E. backend.
- API integration will be defined later in coordination with the main backend and frontend interfaces.