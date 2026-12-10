"""SpongeBob RAG — question answering over CMPE course materials.

Streamlit demo app for the CMPE-255 final project (Team SpongeBob:
Weihao Fu, Ngan Nhu Ly).

Run (project venv active, Ollama server running):
    bash scripts/start_ollama.sh
    streamlit run app.py

The app loads a prebuilt FAISS index from data/index/ (build one with
``python scripts/build_index.py --chunk-tokens 512``), embeds the
question with nomic-embed-text, retrieves the top-k chunks, and asks the
local Llama 3.2 model to answer from those chunks only, with citations.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import streamlit as st

sys.path.insert(0, str(Path(__file__).resolve().parent))

from src import ollama_client, rag
from src.vector_store import DenseStore

ROOT = Path(__file__).resolve().parent
INDEX_DIR = ROOT / "data" / "index"
DEFAULT_INDEX = "index_256"  # best retrieval config (MRR 0.648 @ k=5)


@st.cache_resource(show_spinner="Loading the vector index ...")
def load_store(name: str) -> DenseStore:
    return DenseStore.load(INDEX_DIR / name)


def available_indexes() -> list[str]:
    if not INDEX_DIR.exists():
        return []
    return sorted(d.name for d in INDEX_DIR.iterdir() if d.is_dir())


def load_manifest(name: str) -> dict:
    path = INDEX_DIR / name / "manifest.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


st.set_page_config(page_title="SpongeBob RAG — Course Q&A", layout="wide")
st.title("SpongeBob RAG — CMPE Course Materials Q&A")
st.markdown(
    "Ask a question about the CMPE-256 / CMPE-272 lecture materials. "
    "The system retrieves the most relevant passages and answers from "
    "them only, with citations. Everything runs locally: "
    "nomic-embed-text embeddings, FAISS retrieval, Llama 3.2 generation."
)

indexes = available_indexes()
if not indexes:
    st.error(
        "No index found in data/index/. Build one first:\n\n"
        "    python scripts/build_index.py --chunk-tokens 512"
    )
    st.stop()

with st.sidebar:
    st.header("Settings")
    index_name = st.selectbox(
        "Index (chunk size)",
        indexes,
        index=indexes.index(DEFAULT_INDEX) if DEFAULT_INDEX in indexes else 0,
    )
    top_k = st.slider("Top-k retrieved chunks", 1, 10, 5)
    st.header("Corpus")
    manifest = load_manifest(index_name)
    if manifest:
        st.write(f"Documents: {manifest.get('n_documents')}")
        st.write(f"Chunks: {manifest.get('n_chunks')}")
        st.write(f"Total words: {manifest.get('total_words'):,}")
        st.write(f"Embedding model: {manifest.get('embedding_model')}")
        st.write(f"Chunk size: {manifest.get('chunk_tokens')} tokens")
    try:
        version = ollama_client.check_server()
        st.success(f"Ollama server up (v{version.get('version')})")
    except RuntimeError as exc:
        st.error(str(exc))

store = load_store(index_name)

question = st.text_input(
    "Your question",
    placeholder="e.g. What is CRISP-DM?",
)
if st.button("Ask", type="primary") and question.strip():
    with st.spinner("Retrieving passages and generating an answer ..."):
        answer = rag.answer_question(store, question.strip(), top_k=top_k)
    st.subheader("Answer")
    st.write(answer.answer)
    st.subheader(f"Sources (top {len(answer.chunks)})")
    for chunk in answer.chunks:
        with st.expander(
            f"[{chunk.rank}] {chunk.source} — score {chunk.score:.3f}"
        ):
            st.write(chunk.text)
