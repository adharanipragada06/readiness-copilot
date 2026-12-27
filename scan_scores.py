"""scan_scores.py: show how every test question scores against every policy section.

Used to choose the min_score cutoff from data instead of a guess. It does not
call Claude, so it is free and takes a few seconds.

For each question it prints the best-scoring section, and for questions that
should be answered, the best score among the sections we expect to be cited.

Usage:
  python scan_scores.py
"""
import json
import re
from pathlib import Path

import chromadb
import yaml
from sentence_transformers import SentenceTransformer


def section_number(heading):
    match = re.match(r"\s*(\d+)\.", heading)
    return int(match.group(1)) if match else None


def main():
    config = yaml.safe_load(Path("chunking.yaml").read_text(encoding="utf-8"))
    cases = json.loads(Path("tests/rag-questions.json").read_text(encoding="utf-8"))

    client = chromadb.PersistentClient(path=config["db_path"])
    collection = client.get_collection(f"{config['collection_name']}-v{config['version']}")
    model = SentenceTransformer(config["embedding_model"])
    total = collection.count()

    print(f"Current min_score: {config['min_score']}\n")
    print(f"{'#':>2}  {'expect':<8} {'best':>5} {'best section':<34} expected sections (score)")

    answer_lows = []   # best score of an expected section, per answerable question
    decline_highs = []  # best score of any section, per decline question

    for case in cases:
        vector = model.encode(case["question"]).tolist()
        results = collection.query(query_embeddings=[vector], n_results=total)
        scores = {}
        for meta, distance in zip(results["metadatas"][0], results["distances"][0]):
            scores[section_number(meta["section"])] = 1 - distance
        best_number = max(scores, key=scores.get)
        best = scores[best_number]

        wanted = sorted(set(case["cite_all"]) | set(case["cite_any"]))
        shown = ", ".join(f"{n}: {scores[n]:.2f}" for n in wanted)
        print(f"{case['id']:>2}  {case['expect']:<8} {best:>5.2f} section {best_number:<26} {shown}")

        if case["expect"] == "answer":
            answer_lows.append((case["id"], max(scores[n] for n in wanted)))
        else:
            decline_highs.append((case["id"], best))

    lowest_answer = min(answer_lows, key=lambda x: x[1])
    highest_decline = max(decline_highs, key=lambda x: x[1])
    print("\nLowest score of an expected section on an answerable question: "
          f"{lowest_answer[1]:.2f} (question {lowest_answer[0]})")
    print(f"Highest score of any section on a no-answer question:          "
          f"{highest_decline[1]:.2f} (question {highest_decline[0]})")
    if lowest_answer[1] > highest_decline[1]:
        print("A cutoff between these two numbers separates the groups cleanly.")
    else:
        print("The groups overlap, so no single cutoff separates them cleanly.")


if __name__ == "__main__":
    main()
