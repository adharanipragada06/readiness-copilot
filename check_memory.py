"""check_memory.py: measure how much memory the web app needs.

Loads what app.py loads, one piece at a time, and prints the memory used after
each step. It does not call Claude, so it costs nothing.

Why: free hosting for Streamlit apps has roughly a 1 GB memory limit, so we
want to know if the app fits before spending time on deployment.

Usage:
  pip install psutil
  python check_memory.py
"""
import os
import sys
from pathlib import Path

try:
    import psutil
except ImportError:
    sys.exit("Install psutil first:  pip install psutil")

process = psutil.Process(os.getpid())


def mb():
    return process.memory_info().rss / (1024 * 1024)


def step(label):
    print(f"{label:<44} {mb():>6.0f} MB")


def main():
    import yaml

    config = yaml.safe_load(Path("chunking.yaml").read_text(encoding="utf-8"))

    print("Memory used by this Python process after each step:\n")
    step("Python started")

    import streamlit  # noqa: F401
    step("Imported streamlit")

    import chromadb  # noqa: F401
    step("Imported chromadb")

    from sentence_transformers import SentenceTransformer
    step("Imported sentence-transformers (and torch)")

    import answer
    model = SentenceTransformer(config["embedding_model"])
    step("Loaded the embedding model")

    answer.SentenceTransformer = lambda name: model
    answer.retrieve("Does a hotfix need approval?", config)
    step("Ran one search")

    for question in ["What must a rollback plan contain?", "What is the vacation policy?"]:
        answer.retrieve(question, config)
    step("Ran three searches in total")

    total = mb()
    print(f"\nTotal: {total:.0f} MB. The web server adds roughly 100 MB on top while the app runs.")
    estimate = total + 100
    if estimate < 700:
        print(f"Estimate about {estimate:.0f} MB: comfortable under a 1 GB limit.")
    elif estimate < 900:
        print(f"Estimate about {estimate:.0f} MB: risky under a 1 GB limit. Expect trouble with several visitors.")
    else:
        print(f"Estimate about {estimate:.0f} MB: likely too big for a 1 GB limit.")
    print("Windows and the hosting machine can differ a little, so treat this as a guide.")


if __name__ == "__main__":
    main()
