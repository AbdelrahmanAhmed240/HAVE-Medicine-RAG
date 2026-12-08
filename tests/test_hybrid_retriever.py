import pytest
from src.retrieval.hybird.hybrid_retriever import HybridRetriever

@pytest.fixture(scope="module")
def retriever():
    return HybridRetriever(
        candidate_k=10,
    )

def test_hybrid_retrieval(retriever):

    queries = [
        "I have a headache, what do you have for it?",
        "My stomach is burning.",
        "I feel bloated and have gas.",
        "I have a cold and a runny nose.",
        "I have stomach cramps.",
    ]

    for query in queries:

        results = retriever.retrieve(query, top_k=5)

        print("\n" + "=" * 60)
        print(f"User Query: {query}")
        print("=" * 60)

        if not results:
            print("No relevant medicines found.")
            continue

        for i, result in enumerate(results, start=1):

            print(f"\n{i}. {result['medicine_name']}")
            print(f"Hybrid Score: {result['hybrid_score']}")
            print(f"Rerank Score: {result['rerank_score']}")
            print(f"Dense Rank: {result['dense_rank']}")
            print(f"BM25 Rank: {result['lexical_rank']}")
            print(
                f"Ingredients: {result['metadata']['active_ingredients']}"
            )

        assert len(results) <= 5

        names = [result["medicine_name"] for result in results]

        assert len(names) == len(set(names))

        scores = [result["rerank_score"] for result in results]

        assert scores == sorted(scores, reverse=True)

def test_empty_query(retriever):

    with pytest.raises(ValueError):
        retriever.retrieve("")

def test_invalid_top_k(retriever):

    with pytest.raises(ValueError):
        retriever.retrieve("headache", top_k=0)