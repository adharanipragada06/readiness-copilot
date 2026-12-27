"""app.py: a simple web screen for asking questions about the release policy.

Run locally:
  streamlit run app.py

It reuses answer.py (retrieve, ask Claude, check citations), so the web screen
and the command line give the same answers. All policy content is made up.
"""
import os
from pathlib import Path

import chromadb
import streamlit as st
import yaml
from dotenv import load_dotenv
from sentence_transformers import SentenceTransformer

import answer
import ingest

st.set_page_config(page_title="Release policy Q&A", page_icon="📋")

load_dotenv()
try:  # on a hosted app the key comes from the host's secrets, not from .env
    if "ANTHROPIC_API_KEY" in st.secrets:
        os.environ["ANTHROPIC_API_KEY"] = st.secrets["ANTHROPIC_API_KEY"]
except Exception:
    pass

CONFIG = yaml.safe_load(Path("chunking.yaml").read_text(encoding="utf-8"))
MAX_QUESTIONS = 10   # per visitor session, to limit cost on a public page
MAX_CHARS = 300

EXAMPLES = [
    "Does a hotfix need approval?",
    "Can the author approve their own release?",
    "What must a rollback plan contain?",
    "What is the vacation policy?",
]


@st.cache_resource
def embedding_model(name):
    """Load the embedding model once and reuse it."""
    return SentenceTransformer(name)


# answer.retrieve() and ingest.store_chunks() each ask for the model by name.
# Give both the cached one, so only one copy is ever in memory.
answer.SentenceTransformer = embedding_model
ingest.SentenceTransformer = embedding_model


@st.cache_resource
def ensure_index():
    """Build the index on first start if it is not there (it is not stored in Git)."""
    name = f"{CONFIG['collection_name']}-v{CONFIG['version']}"
    if Path(CONFIG["db_path"]).exists():
        try:
            chromadb.PersistentClient(path=CONFIG["db_path"]).get_collection(name)
            return
        except Exception:
            pass
    ingest.main()


def set_question(text):
    st.session_state["question"] = text


st.title("Release policy Q&A")
st.caption(
    "Answers come only from a made-up release policy, with the sections it used shown as sources. "
    "AI can be wrong, so check the sources. A person makes release decisions."
)

with st.spinner("Preparing the policy index (first start only)..."):
    ensure_index()

st.write("Try one:")
columns = st.columns(2)
for i, example in enumerate(EXAMPLES):
    columns[i % 2].button(example, on_click=set_question, args=(example,), use_container_width=True)

question = st.text_input("Ask a question about the policy", key="question", max_chars=MAX_CHARS)

if st.button("Ask", type="primary"):
    used = st.session_state.get("used", 0)
    if not question.strip():
        st.info("Type a question first.")
    elif used >= MAX_QUESTIONS:
        st.warning("That is the limit for this visit. Reload the page to ask more.")
    else:
        st.session_state["used"] = used + 1
        try:
            with st.spinner("Searching the policy and writing the answer..."):
                sections = answer.retrieve(question, CONFIG)
                data = None
                if sections:
                    text, usage = answer.ask_claude(question, sections)
                    data = answer.parse_answer(text)

            if not sections or data is None or data.get("answerable") is False:
                st.warning("I can't answer that from the release policy.")
                if data and data.get("answer"):
                    st.write(data["answer"])
            else:
                st.subheader("Answer")
                st.write(data.get("answer", ""))

                retrieved = {s["section"] for s in sections}
                citations = data.get("citations", [])
                valid = [c for c in citations if c in retrieved]
                invalid = [c for c in citations if c not in retrieved]
                st.subheader("Sources")
                for heading in valid:
                    st.write(f"- release-policy.md, section {heading}")
                if invalid:
                    st.error(f"Claude cited sections that were not retrieved: {invalid}")

            if sections:
                with st.expander("Sections searched"):
                    for s in sections:
                        st.markdown(f"**{s['section']}** (match score {s['score']:.2f})")
                        st.write(s["text"])
        except Exception as error:
            st.error(f"Something went wrong: {error}")

st.caption(f"Questions used this visit: {st.session_state.get('used', 0)} of {MAX_QUESTIONS}")
