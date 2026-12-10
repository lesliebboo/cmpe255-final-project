"""Retrieval-augmented answering over a loaded dense index.

The generator is the local Llama 3.2 model served by Ollama. Answers are
grounded: the prompt contains only the retrieved chunks, the model is
told to answer from them, and every answer is returned together with the
chunks it cites so the reader can check it.
"""

from __future__ import annotations

from dataclasses import dataclass

from . import ollama_client
from .vector_store import DenseStore

ANSWER_PROMPT = """You answer questions using ONLY the context passages below.
The passages come from SJSU CMPE course lecture materials.
Rules:
- If the context does not contain the answer, say "I don't know based on the provided course materials." Do not invent facts.
- Keep the answer short (2-4 sentences) and factual.
- After each factual sentence, add the citation of the passage it came from, like [1] or [2].

Context:
{context}

Question: {question}

Answer:"""

JUDGE_PROMPT = """Decide whether the ANSWER below is fully supported by the CONTEXT passages.
- Answer "YES" if every factual claim in the answer appears in the context.
- Answer "NO" if any factual claim is missing from, or contradicts, the context.
- Reply with exactly one word: YES or NO.

CONTEXT:
{context}

ANSWER:
{answer}

Verdict:"""


@dataclass
class RetrievedChunk:
    rank: int
    chunk_id: str
    source: str
    text: str
    score: float


@dataclass
class Answer:
    question: str
    answer: str
    chunks: list[RetrievedChunk]


def retrieve(store: DenseStore, question: str, top_k: int) -> list[RetrievedChunk]:
    """Embed the question and return the top-k chunks with scores."""
    qvec = ollama_client.embed_one(question)
    hits = store.search(qvec, top_k)
    out: list[RetrievedChunk] = []
    for rank, (pos, score) in enumerate(hits, start=1):
        chunk = store.chunks[pos]
        out.append(
            RetrievedChunk(
                rank=rank,
                chunk_id=chunk["chunk_id"],
                source=chunk["source"],
                text=chunk["text"],
                score=score,
            )
        )
    return out


def _render_context(chunks: list[RetrievedChunk]) -> str:
    parts = []
    for i, c in enumerate(chunks, start=1):
        parts.append(f"[{i}] (source: {c.source})\n{c.text}")
    return "\n\n".join(parts)


def answer_question(
    store: DenseStore,
    question: str,
    top_k: int = 5,
    num_predict: int = 400,
) -> Answer:
    """Retrieve top-k chunks and generate a cited answer from them."""
    chunks = retrieve(store, question, top_k)
    if not chunks:
        return Answer(
            question=question,
            answer="I don't know based on the provided course materials.",
            chunks=[],
        )
    context = _render_context(chunks)
    prompt = ANSWER_PROMPT.format(context=context, question=question)
    answer = ollama_client.generate(prompt, num_predict=num_predict)
    return Answer(question=question, answer=answer, chunks=chunks)


def judge_faithfulness(
    chunks: list[RetrievedChunk], answer: str
) -> tuple[bool, str]:
    """LLM-as-judge: is the answer fully supported by the retrieved chunks?

    Returns ``(verdict, raw_text)``. ``verdict`` is True for a YES
    verdict. Any unparsable verdict counts as False (not faithful) so
    the metric never inflates; the raw text is returned so the caller
    can audit why.
    """
    if not chunks or not answer.strip():
        return False, ""
    context = _render_context(chunks)
    prompt = JUDGE_PROMPT.format(context=context, answer=answer)
    verdict = ollama_client.generate(prompt, num_predict=10).strip()
    return verdict.upper().startswith("YES"), verdict


def lexical_support(chunks: list[RetrievedChunk], answer: str) -> float:
    """Fraction of the answer's content words that appear in the chunks.

    A cheap, deterministic second signal next to the LLM judge. Stopwords
    are ignored; words are lowercased and stripped of punctuation.
    """
    import re

    stop = {
        "the", "a", "an", "is", "are", "was", "were", "be", "been", "of",
        "to", "in", "on", "for", "and", "or", "with", "by", "as", "at",
        "it", "its", "this", "that", "these", "those", "from", "which",
        "what", "when", "where", "how", "why", "who", "can", "could",
        "should", "would", "will", "may", "might", "do", "does", "did",
        "not", "no", "yes", "if", "then", "than", "also", "such", "into",
        "about", "over", "under", "between", "through", "after", "before",
        "based", "using", "used", "use",
    }
    words = set(
        w
        for w in re.findall(r"[a-z0-9]+", answer.lower())
        if w not in stop and len(w) > 2
    )
    if not words:
        return 0.0
    context = " ".join(c.text for c in chunks).lower()
    hit = sum(1 for w in words if w in context)
    return hit / len(words)
