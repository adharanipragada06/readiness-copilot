"""search.py: find the policy sections closest in meaning to a question.

Usage:
  python search.py "What must a rollback plan contain?"
"""
import sys
from pathlib import Path

import chromadb
import yaml
from sentence_transformers import SentenceTransformer

CONFIG_FILE = Path("chunking.yaml")


def main():
    if len(sys.argv) < 2:
        sys.exit('Usage: python search.py "your question"')
    question = " ".join(sys.argv[1:])

    config = yaml.safe_load(CONFIG_FILE.read_text(encoding="utf-8"))
    name = f"{config['collection_name']}-v{config['version']}"

    if not Path(config["db_path"]).exists():
        sys.exit("No database found. Run python ingest.py first.")
    client = chromadb.PersistentClient(path=config["db_path"])
    try:
        collection = client.get_collection(name)
    except Exception:
        sys.exit(f"Collection '{name}' not found. Run python ingest.py first.")

    model = SentenceTransformer(config["embedding_model"])
    question_vector = model.encode(question).tolist()
    results = collection.query(query_embeddings=[question_vector], n_results=3)
    best_score = 1 - results["distances"][0][0]
    if best_score < config["min_score"]:
        print(f"\nQuestion: {question}\n")
        print(f"No relevant section found (best score {best_score:.2f} is below {config['min_score']}).")
        print("Declining to answer.")
        return
    print(f"\nQuestion: {question}\n")
    for text, meta, distance in zip(
        results["documents"][0], results["metadatas"][0], results["distances"][0]
    ):
        score = 1 - distance  # with cosine, similarity = 1 - distance
        if score < config["min_score"]:
            continue
        print(f"{score:.2f}  {meta['source']}, section {meta['section']}")
        print(f"      {text[:100]}...\n")


if __name__ == "__main__":
    main()