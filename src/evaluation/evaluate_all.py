import json
from pathlib import Path
from src.retrieval.dense.dense_retriever import DenseRetriever
from src.retrieval.lexical.bm25_retriever import BM25Retriever
from src.retrieval.hybird.hybrid_retriever import HybridRetriever

BASE_DIR = Path(__file__).resolve().parents[2]
EVALUATION_DIR = BASE_DIR / "data" / "evaluation"

TOP_K = 3
SHOW_ERROR_ANALYSIS = True

def load_json(filename):
    with open(EVALUATION_DIR / filename, encoding="utf-8") as file:
        return json.load(file)

def format_structured_input(data):
    return (
        f"Location: {data['symptom_location']}. "
        f"Symptoms: {data['symptom_description']}. "
        f"Duration: {data['duration']}. "
        f"Severity: {data['severity']}. "
        f"Risk factors: {', '.join(data['risk_factors']) or 'None'}."
    )

def evaluate_query(retriever, query, expected):
    retrieved = [
        item["medicine_name"]
        for item in retriever.retrieve(query, top_k=TOP_K)
    ]

    expected_set = set(expected)
    retrieved_set = set(retrieved)

    relevant = len(expected_set & retrieved_set)

    precision = relevant / TOP_K
    recall = relevant / len(expected)

    mrr = next(
        (1 / rank for rank, medicine in enumerate(retrieved, 1)
         if medicine in expected_set),
        0,
    )

    return {
        "precision": precision,
        "recall": recall,
        "reciprocal_rank": mrr,
        "retrieved": retrieved,
        "missing": sorted(expected_set - retrieved_set),
        "unexpected": sorted(retrieved_set - expected_set),
    }

def evaluate_group(retriever, cases, query_builder):
    records = []

    for case in cases:
        expected = case["expected_medicines"]

        if not expected:
            continue

        query = query_builder(case)
        result = evaluate_query(retriever, query, expected)

        records.append({
            "case": case,
            "query": query,
            "expected": expected,
            **result,
        })

    if not records:
        return (0, 0, 0), records

    averages = tuple(
        sum(record[metric] for record in records) / len(records)
        for metric in ("precision", "recall", "reciprocal_rank")
    )

    return averages, records

def print_error_analysis(title, retrievers, results):
    if not SHOW_ERROR_ANALYSIS:
        return

    print(f"\n{'=' * 78}")
    print(f"ERROR ANALYSIS - {title}")
    print("=" * 78)

    case_count = len(next(iter(results.values())))
    error_count = 0

    for index in range(case_count):
        records = {
            name: cases[index]
            for name, cases in results.items()
        }

        if not any(
            record["missing"] or record["unexpected"]
            for record in records.values()
        ):
            continue

        error_count += 1
        first = next(iter(records.values()))

        print(f"\nCase {index + 1}")
        print(f"Query: {first['query']}")
        print(f"Expected: {first['expected']}")

        for name, _ in retrievers:
            record = records[name]

            print(f"\n  {name}")
            print(f"  Retrieved: {record['retrieved']}")
            print(f"  Missing: {record['missing']}")
            print(f"  Unexpected: {record['unexpected']}")

    if not error_count:
        print("No retrieval errors found.")

    print(f"\nCases with retrieval errors: {error_count}/{case_count}")

def print_results(title, retrievers, cases, query_builder):
    print(f"\n{'=' * 78}")
    print(title)
    print("=" * 78)
    print(f"{'Retriever':<22}{'Precision@3':<18}{'Recall@3':<18}{'MRR':<10}")
    print("-" * 78)

    results = {}

    for name, retriever in retrievers:
        averages, records = evaluate_group(
            retriever, cases, query_builder
        )

        precision, recall, mrr = averages

        print(f"{name:<22}{precision:<18.4f}{recall:<18.4f}{mrr:<10.4f}")
        results[name] = records

    print_error_analysis(title, retrievers, results)

def evaluate_all():
    queries = load_json("queries.json")
    scenarios = load_json("frontend_scenarios.json")

    dense = DenseRetriever()
    bm25 = BM25Retriever()

    retrievers = [
        ("Dense", dense),
        ("BM25", bm25),
        ("Hybrid (RRF)", HybridRetriever(
            dense_retriever=dense,
            bm25_retriever=bm25,
            use_reranker=False,
        )),
        ("Hybrid (RRF + Reranker)", HybridRetriever(
            dense_retriever=dense,
            bm25_retriever=bm25,
            use_reranker=True,
        )),
    ]

    print("\nRETRIEVAL EVALUATION")
    print(f"Top K: {TOP_K}")

    for query_type in ("semantic", "lexical", "hybrid"):
        cases = [
            case for case in queries
            if case["query_type"] == query_type
        ]

        print_results(
            f"{query_type.upper()} QUERIES ({len(cases)} cases)",
            retrievers,
            cases,
            lambda case: case["query"],
        )

    safe_cases = [
        case for case in scenarios
        if case["safety_action"] == "normal_retrieval"
    ]

    print_results(
        f"FRONTEND - STRUCTURED INPUT ({len(safe_cases)} cases)",
        retrievers,
        safe_cases,
        lambda case: format_structured_input(case["structured_input"]),
    )

    print_results(
        f"FRONTEND - NORMAL PROMPT ({len(safe_cases)} cases)",
        retrievers,
        safe_cases,
        lambda case: case["normal_prompt"],
    )

    print(f"\n{'=' * 65}")
    print("SAFETY SCENARIOS")
    print("=" * 65)

    for action in sorted({case["safety_action"] for case in scenarios}):
        count = sum(case["safety_action"] == action for case in scenarios)
        print(f"{action}: {count}")

if __name__ == "__main__":
    evaluate_all()