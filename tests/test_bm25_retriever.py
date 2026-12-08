import pytest
from src.retrieval.lexical.bm25_retriever import BM25Retriever

def test_bm25_retrieval():

    retriever = BM25Retriever()

    queries = [
        "I have a headache, what do you have for it?",
        "My stomach is burning.",
        "I feel bloated and have gas.",
        "I have a cold and a runny nose.",
        "I have stomach cramps.",
    ]

    for query in queries:

        results = retriever.retrieve(query, top_k=3)

        print("\n" + "=" * 60)
        print(f"User Query: {query}")
        print("=" * 60)

        for i, result in enumerate(results, start=1):
            print(f"\n{i}. {result['medicine_name']}")
            print(f"BM25 Score: {result['bm25_score']}")
            print(f"Ingredients: {result['metadata']['active_ingredients']}")

        assert len(results) <= 3

def test_empty_query():

    retriever = BM25Retriever()

    with pytest.raises(ValueError):
        retriever.retrieve("")

def test_invalid_top_k():

    retriever = BM25Retriever()

    with pytest.raises(ValueError):
        retriever.retrieve("headache", top_k=0)