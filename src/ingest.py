"""Corpus ingestion: load extracted course-material text files, clean them,
drop duplicates, and split them into overlapping chunks.

Corpus source
-------------
The raw text files in ``data/raw_text/`` were extracted from the user's
CMPE course materials (``~/workspace/course-materials/``) with the
``pdftotext -layout`` command-line tool (plus a few plain .txt/.md files
copied verbatim). The CMPE-255 folder on disk is empty, so the corpus is
the CMPE-256 and CMPE-272 lecture decks, workshops, hackathon notes,
transcripts and study guides that were actually present.

Chunking
---------
Chunks are built by packing whole sentences up to a target size in
*tokens*. Tokens are estimated as ``words / 0.75`` (roughly 1.33 tokens
per word, the usual rule of thumb for English text). Consecutive chunks
overlap by ``overlap_tokens`` worth of trailing sentences so that facts
spanning a boundary are not lost.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path

# Files with fewer words than this are not useful as retrieval sources
# (e.g. a 7-word note) and are skipped. Skipped files are recorded.
MIN_WORDS = 50
# Two files whose word sets are this similar are treated as the same
# document (the course folder contains the same deck filed twice).
NEAR_DUP_JACCARD = 0.95

_SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])")
_WHITESPACE = re.compile(r"\s+")


@dataclass
class Chunk:
    """One retrievable unit of the corpus."""

    chunk_id: str
    source: str  # file name inside data/raw_text/
    course: str  # CMPE-256 / CMPE-272 / other, parsed from the file name
    text: str
    n_words: int
    n_tokens_est: int


def clean_text(text: str) -> str:
    """Collapse whitespace and drop empty / fragment-only lines."""
    lines = []
    for line in text.splitlines():
        line = _WHITESPACE.sub(" ", line).strip()
        if len(line) >= 3:
            lines.append(line)
    return "\n".join(lines)


def _norm_key(text: str) -> str:
    return _WHITESPACE.sub(" ", text.lower()).strip()


def _word_set(text: str) -> set[str]:
    return set(_norm_key(text).split())


def _jaccard(a: set[str], b: set[str]) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def load_documents(raw_dir: str | Path) -> tuple[list[dict], list[dict]]:
    """Load, clean and de-duplicate the raw text files.

    Returns ``(documents, manifest)``. ``documents`` is a list of
    ``{"source": ..., "course": ..., "text": ...}`` dicts. ``manifest``
    records one entry per input file with what happened to it.
    """
    raw_dir = Path(raw_dir)
    manifest: list[dict] = []
    documents: list[dict] = []
    seen_hashes: set[str] = set()
    kept_word_sets: list[tuple[str, set[str]]] = []

    for path in sorted(raw_dir.glob("*.txt")):
        raw = path.read_text(errors="ignore")
        text = clean_text(raw)
        n_words = len(text.split())
        entry: dict = {
            "source": path.name,
            "n_words_raw": n_words,
            "status": "kept",
        }
        if n_words < MIN_WORDS:
            entry["status"] = "skipped: too short"
            manifest.append(entry)
            continue
        digest = hashlib.md5(_norm_key(text).encode("utf-8")).hexdigest()
        if digest in seen_hashes:
            entry["status"] = "skipped: exact duplicate"
            manifest.append(entry)
            continue
        words = _word_set(text)
        duplicate_of = None
        for other_name, other_words in kept_word_sets:
            if _jaccard(words, other_words) >= NEAR_DUP_JACCARD:
                duplicate_of = other_name
                break
        if duplicate_of is not None:
            entry["status"] = f"skipped: near-duplicate of {duplicate_of}"
            manifest.append(entry)
            continue
        seen_hashes.add(digest)
        kept_word_sets.append((path.name, words))
        course = "CMPE-256" if path.name.startswith("CMPE-256") else (
            "CMPE-272" if path.name.startswith("CMPE-272") else "other"
        )
        documents.append({"source": path.name, "course": course, "text": text})
        manifest.append(entry)
    return documents, manifest


def _sentences(text: str) -> list[str]:
    """Split text into sentences (newlines already mark slide lines)."""
    pieces: list[str] = []
    for line in text.split("\n"):
        line = line.strip()
        if not line:
            continue
        parts = _SENTENCE_SPLIT.split(line)
        pieces.extend(p.strip() for p in parts if p.strip())
    return pieces


def chunk_document(
    doc: dict, chunk_tokens: int, overlap_tokens: int
) -> list[Chunk]:
    """Split one document into overlapping sentence-packed chunks."""
    words_per_token = 0.75
    budget_words = max(20, int(chunk_tokens * words_per_token))
    overlap_words = max(0, int(overlap_tokens * words_per_token))
    sentences = _sentences(doc["text"])
    sent_words = [len(s.split()) for s in sentences]

    chunks: list[Chunk] = []
    idx = 0
    n = len(sentences)
    chunk_no = 0
    while idx < n:
        words = 0
        end = idx
        while end < n and words + sent_words[end] <= budget_words:
            words += sent_words[end]
            end += 1
        if end == idx:  # a single sentence exceeds the budget: keep it whole
            end = idx + 1
            words = sent_words[idx]
        text = " ".join(sentences[idx:end])
        chunk_no += 1
        chunks.append(
            Chunk(
                chunk_id=f"{doc['source']}::c{chunk_no}",
                source=doc["source"],
                course=doc["course"],
                text=text,
                n_words=len(text.split()),
                n_tokens_est=int(len(text.split()) / words_per_token),
            )
        )
        if end >= n:
            break
        # Next chunk starts overlap_words back, at a sentence boundary.
        back = 0
        start = end
        while start > idx and back + sent_words[start - 1] <= overlap_words:
            back += sent_words[start - 1]
            start -= 1
        idx = max(start, idx + 1)
    return chunks


def chunk_corpus(
    documents: list[dict], chunk_tokens: int, overlap_tokens: int
) -> list[Chunk]:
    """Chunk every document; chunk ids are stable for a given config."""
    all_chunks: list[Chunk] = []
    for doc in documents:
        all_chunks.extend(chunk_document(doc, chunk_tokens, overlap_tokens))
    return all_chunks


def chunks_to_json(chunks: list[Chunk]) -> list[dict]:
    return [asdict(c) for c in chunks]
