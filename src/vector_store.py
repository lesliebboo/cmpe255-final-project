"""Local vector stores.

Dense store: FAISS ``IndexFlatIP`` over L2-normalised embeddings, which
is exactly cosine similarity. The index and the chunk metadata are saved
next to each other so an index can be reloaded without re-embedding.

Sparse baseline: TF-IDF (``sklearn``) over the same chunks, used as the
classical-retrieval comparison point in the ablation. No embedding model
is needed for the baseline.
"""

from __future__ import annotations

import json
from pathlib import Path

import faiss
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer


class DenseStore:
    """FAISS cosine-similarity store over precomputed embeddings."""

    def __init__(self, chunks: list[dict], embeddings: np.ndarray):
        self.chunks = chunks
        vecs = np.asarray(embeddings, dtype=np.float32)
        norms = np.linalg.norm(vecs, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        self.vecs = vecs / norms
        self.index = faiss.IndexFlatIP(self.vecs.shape[1])
        self.index.add(self.vecs)

    def search(self, query_vec: np.ndarray, top_k: int) -> list[tuple[int, float]]:
        """Return ``(chunk_position, cosine_score)`` pairs, best first."""
        q = np.asarray(query_vec, dtype=np.float32).reshape(1, -1)
        q = q / max(np.linalg.norm(q), 1e-9)
        scores, idxs = self.index.search(q, top_k)
        return [
            (int(i), float(s)) for i, s in zip(idxs[0], scores[0]) if i >= 0
        ]

    def save(self, directory: str | Path) -> None:
        directory = Path(directory)
        directory.mkdir(parents=True, exist_ok=True)
        faiss.write_index(self.index, str(directory / "faiss.index"))
        np.save(directory / "embeddings.npy", self.vecs)
        with open(directory / "chunks.json", "w", encoding="utf-8") as f:
            json.dump(self.chunks, f, ensure_ascii=False, indent=1)

    @classmethod
    def load(cls, directory: str | Path) -> "DenseStore":
        directory = Path(directory)
        index = faiss.read_index(str(directory / "faiss.index"))
        vecs = np.load(directory / "embeddings.npy")
        with open(directory / "chunks.json", encoding="utf-8") as f:
            chunks = json.load(f)
        store = cls.__new__(cls)
        store.chunks = chunks
        store.vecs = vecs
        store.index = index
        return store


class TfidfStore:
    """Classical sparse retrieval baseline over the same chunks."""

    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        self.vectorizer = TfidfVectorizer(
            lowercase=True, stop_words="english", max_features=20000
        )
        texts = [c["text"] for c in chunks]
        self.matrix = self.vectorizer.fit_transform(texts)

    def search(self, query: str, top_k: int) -> list[tuple[int, float]]:
        q = self.vectorizer.transform([query])
        scores = (self.matrix @ q.T).toarray().ravel()
        order = np.argsort(-scores)[:top_k]
        return [(int(i), float(scores[i])) for i in order if scores[i] > 0]
