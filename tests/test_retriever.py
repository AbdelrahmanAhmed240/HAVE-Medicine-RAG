from retrieval.dense.dense_retriever import MedicineRetriever

def test_retrieve_medicines():

    retriever = MedicineRetriever()

    queries = [
        "I have a headache, what do you have for it?",
        "My stomach is burning.",
        "I feel bloated and have gas.",
        "I have a cold and a runny nose.",
        "I have stomach cramps."
    ]

    for query in queries:

        results = retriever.retrieve(query, top_k=3)

        print("\n" + "=" * 60)
        print("User Query:", query)
        print("=" * 60)

        if not results:
            print("No medicines found.")
            continue

        for i, medicine in enumerate(results, start=1):

            print(f"\n{i}. {medicine['medicine_name']}")
            print(f"Score: {medicine['relevance_score']}")
            print(f"Ingredients: {medicine['metadata']['active_ingredients']}")

def test_empty_query():

    retriever = MedicineRetriever()

    try:
        retriever.retrieve("")
        assert False, "Expected ValueError"

    except ValueError:
        pass

def test_empty_collection():

    from unittest.mock import patch

    with patch("src.retrieval.retriever.EmbeddingGenerator"), \
         patch("src.retrieval.retriever.ChromaStore"):

        retriever = MedicineRetriever()
        retriever.store.collection.count.return_value = 0

        results = retriever.retrieve("I have a headache")

        assert results == []