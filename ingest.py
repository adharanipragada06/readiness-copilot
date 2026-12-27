"""ingest.py: cut the release policy into chunks, embed them and store them in Chroma.

Run this again whenever the policy or chunking.yaml changes.

Usage:
  python ingest.py
"""
import sys
from pathlib import Path

import chromadb
import yaml
from sentence_transformers import SentenceTransformer

CONFIG_FILE = Path("chunking.yaml")


def load_config():
    """Read the settings from chunking.yaml."""
    if not CONFIG_FILE.exists():
        sys.exit("Could not find chunking.yaml. Run this from the project folder.")
    return yaml.safe_load(CONFIG_FILE.read_text(encoding="utf-8"))


def chunk_policy(text, split_on, document_name, bullet_sections=()):
    """Cut the policy text into one chunk per section.

    A section named in bullet_sections (a list of definitions, say) is cut
    further, into one chunk per bullet, so each term can be found on its own.
    """
    sections = []  # each item is [heading, [lines of that section]]
    for line in text.splitlines():
        if line.startswith(split_on):
            heading = line[len(split_on):].strip()
            sections.append([heading, []])
        elif sections:
            sections[-1][1].append(line)

    chunks = []
    for heading, lines in sections:
        if heading in bullet_sections:
            for line in lines:
                line = line.strip()
                if not line.startswith("- "):
                    continue
                bullet = line[2:].strip()
                # "**Open finding:** a security finding..." -> label "Open finding"
                term = bullet.split(":**")[0].strip("* ") if ":**" in bullet else bullet[:40]
                chunks.append({"source": document_name, "section": f"{heading}: {term}", "text": bullet})
            continue
        body = "\n".join(lines).strip()
        if body:
            chunks.append({"source": document_name, "section": heading, "text": body})
    return chunks


def store_chunks(chunks, config):
    """Embed every chunk and save it in Chroma. Returns the collection name."""
    model = SentenceTransformer(config["embedding_model"])

    # The heading carries meaning, so it is embedded together with the text.
    texts_to_embed = [f"{c['section']}\n{c['text']}" for c in chunks]
    embeddings = model.encode(texts_to_embed).tolist()

    client = chromadb.PersistentClient(path=config["db_path"])
    name = f"{config['collection_name']}-v{config['version']}"
    try:
        client.delete_collection(name)  # rebuild from scratch each time
    except Exception:
        pass
    collection = client.create_collection(name=name, metadata={"hnsw:space": "cosine"})

    collection.add(
        ids=[f"{c['source']} | {c['section']}" for c in chunks],
        documents=[c["text"] for c in chunks],
        embeddings=embeddings,
        metadatas=[
            {
                "source": c["source"],
                "section": c["section"],
                "chunking_version": config["version"],
                "embedding_model": config["embedding_model"],
            }
            for c in chunks
        ],
    )
    return name


def main():
    config = load_config()
    policy_path = Path(config["policy_file"])
    if not policy_path.exists():
        sys.exit(f"Could not find the policy file: {policy_path}")

    text = policy_path.read_text(encoding="utf-8")
    chunks = chunk_policy(
        text, config["split_on"], policy_path.name, config.get("split_bullets_in", [])
    )
    print(f"Chunking settings version {config['version']}: {len(chunks)} chunks")
    for chunk in chunks:
        if len(chunk["text"]) > config["max_chars"]:
            print(f"  Warning: '{chunk['section']}' is longer than max_chars")

    print("Embedding the chunks and storing them in Chroma...", flush=True)
    name = store_chunks(chunks, config)
    print(f"Done. Stored {len(chunks)} chunks in collection '{name}' ({config['db_path']}/).")


if __name__ == "__main__":
    main()