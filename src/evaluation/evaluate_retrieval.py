import json
from pathlib import Path
from src.retrieval.dense.dense_retriever import DenseRetriever

BASE_DIR = Path(__file__).resolve().parents[2]
EVALUATION_FILE = BASE_DIR / "data" / "evaluation" / "queries.json"

TOP_K = 3

def load_queries():
    with open(EVALUATION_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def evaluate_query(retriever, test_case):

    query = test_case["query"]
    expected = set(test_case["expected_medicines"])

    results = retriever.retrieve(query, top_k=TOP_K)

    retrieved = [
        medicine["medicine_name"]
        for medicine in results
    ]

    relevant_count = len(set(retrieved) & expected)

    precision = relevant_count / TOP_K
    recall = relevant_count / len(expected) if expected else 0

    reciprocal_rank = 0

    for rank, medicine_name in enumerate(retrieved, start=1):
        if medicine_name in expected:
            reciprocal_rank = 1 / rank
            break

    return {
        "query": query,
        "retrieved": retrieved,
        "precision": precision,
        "recall": recall,
        "reciprocal_rank": reciprocal_rank,
    }

def evaluate_retrieval():

    queries = load_queries()
    retriever = DenseRetriever()

    total_precision = 0
    total_recall = 0
    total_mrr = 0

    print(f"\nEvaluating Dense Search on {len(queries)} queries...")
    print(f"Top K: {TOP_K}")

    for index, test_case in enumerate(queries, start=1):

        result = evaluate_query(retriever, test_case)

        total_precision += result["precision"]
        total_recall += result["recall"]
        total_mrr += result["reciprocal_rank"]

        print("\n" + "=" * 60)
        print(f"Query {index}: {result['query']}")

        print("\nRetrieved Medicines:")
        for rank, medicine in enumerate(result["retrieved"], start=1):
            print(f"{rank}. {medicine}")

        print(f"\nPrecision@{TOP_K}: {result['precision']:.4f}")
        print(f"Recall@{TOP_K}: {result['recall']:.4f}")
        print(f"Reciprocal Rank: {result['reciprocal_rank']:.4f}")

    total_queries = len(queries)

    if total_queries == 0:
        print("No evaluation queries found.")
        return

    print("\n" + "=" * 60)
    print("DENSE SEARCH EVALUATION RESULTS")
    print("=" * 60)

    print(f"Total Queries: {total_queries}")
    print(f"Average Precision@{TOP_K}: {total_precision / total_queries:.4f}")
    print(f"Average Recall@{TOP_K}: {total_recall / total_queries:.4f}")
    print(f"MRR: {total_mrr / total_queries:.4f}")

if __name__ == "__main__":
    evaluate_retrieval()