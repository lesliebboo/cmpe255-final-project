"""Evaluate the RAG system and write honest, reproducible numbers.

What it measures
----------------
Retrieval (for every configuration):
  * precision@k, recall@k and MRR against relevance labels derived from
    the QA test set. A chunk is relevant to a question if it contains at
    least one of the question's key phrases (see data/qa/qa_test_set.json).
    The rule is mechanical and reproducible; it is also conservative,
    because a chunk can answer a question without containing the exact
    key phrase.
  * Configurations: dense embeddings (nomic-embed-text) at chunk sizes
    256 / 512 / 1024 tokens, top-k 3 / 5 / 10; plus a TF-IDF sparse
    baseline at 512 tokens, top-k 3 / 5 / 10.

Generation (best retrieval configuration only, top-k = 5):
  * An answer is generated for every QA question with the local Llama 3.2
    model, then judged for faithfulness twice: (a) an LLM-as-judge call
    that answers YES/NO to "is every claim in the answer supported by
    the retrieved chunks?", and (b) a deterministic lexical-support
    score (fraction of the answer's content words appearing in the
    retrieved chunks).

Embedding analysis:
  * KMeans (k = 6) over the 512-token chunk embeddings, reduced to 2-D
    with PCA and plotted, with the most frequent terms per cluster.

Usage (project venv active, Ollama server running):
    python scripts/evaluate.py

Outputs (under results/):
  metrics.csv, metrics.md, generation_eval.json, results_summary.md,
  charts/*.png
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from collections import Counter
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import ollama_client, rag
from src.vector_store import DenseStore, TfidfStore

ROOT = Path(__file__).resolve().parent.parent
QA_PATH = ROOT / "data" / "qa" / "qa_test_set.json"
INDEX_DIR = ROOT / "data" / "index"
OUT_DIR = ROOT / "results"
CHUNK_SIZES = [256, 512, 1024]
TOP_KS = [3, 5, 10]
BEST_CHUNK = 512
BEST_K = 5
N_CLUSTERS = 6


def df_to_markdown(df: pd.DataFrame) -> str:
    """Render a DataFrame as a Markdown table (no `tabulate` needed)."""
    cols = list(df.columns)
    header = "| " + " | ".join(cols) + " |"
    sep = "| " + " | ".join("---" for _ in cols) + " |"
    lines = [header, sep]
    for _, row in df.iterrows():
        lines.append(
            "| " + " | ".join(str(v) for v in row.tolist()) + " |"
        )
    return "\n".join(lines) + "\n"


def load_qa(path: str | Path = QA_PATH) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)["questions"]


def relevant_positions(chunks: list[dict], key_phrases: list[str]) -> set[int]:
    """Positions of chunks whose text contains any key phrase."""
    lowered = [p.lower() for p in key_phrases]
    rel = set()
    for i, chunk in enumerate(chunks):
        text = chunk["text"].lower()
        if any(p in text for p in lowered):
            rel.add(i)
    return rel


def retrieval_metrics(ranked: list[int], relevant: set[int], k: int) -> dict:
    """precision@k, recall@k and reciprocal rank for one question."""
    top = ranked[:k]
    hits = [p for p in top if p in relevant]
    precision = len(hits) / k
    recall = len(hits) / len(relevant) if relevant else float("nan")
    rr = 0.0
    for rank, pos in enumerate(top, start=1):
        if pos in relevant:
            rr = 1.0 / rank
            break
    return {"precision": precision, "recall": recall, "rr": rr}


def evaluate_dense(
    questions: list[dict], chunk_tokens: int
) -> tuple[list[dict], DenseStore]:
    """Retrieval metrics for one dense configuration (all top-k values)."""
    store = DenseStore.load(INDEX_DIR / f"index_{chunk_tokens}")
    rows: list[dict] = []
    for q in questions:
        qvec = ollama_client.embed_one(q["question"])
        hits = store.search(qvec, max(TOP_KS))
        ranked = [pos for pos, _ in hits]
        relevant = relevant_positions(store.chunks, q["key_phrases"])
        for k in TOP_KS:
            m = retrieval_metrics(ranked, relevant, k)
            rows.append(
                {
                    "question": q["id"],
                    "method": "dense (nomic-embed-text)",
                    "chunk_tokens": chunk_tokens,
                    "top_k": k,
                    "n_relevant_chunks": len(relevant),
                    "precision": m["precision"],
                    "recall": m["recall"],
                    "rr": m["rr"],
                }
            )
    return rows, store


def evaluate_tfidf(questions: list[dict], chunk_tokens: int = 512) -> list[dict]:
    """Retrieval metrics for the TF-IDF sparse baseline."""
    store512 = DenseStore.load(INDEX_DIR / f"index_{chunk_tokens}")
    tfidf = TfidfStore(store512.chunks)
    rows: list[dict] = []
    for q in questions:
        hits = tfidf.search(q["question"], max(TOP_KS))
        ranked = [pos for pos, _ in hits]
        relevant = relevant_positions(store512.chunks, q["key_phrases"])
        for k in TOP_KS:
            m = retrieval_metrics(ranked, relevant, k)
            rows.append(
                {
                    "question": q["id"],
                    "method": "sparse (TF-IDF)",
                    "chunk_tokens": chunk_tokens,
                    "top_k": k,
                    "n_relevant_chunks": len(relevant),
                    "precision": m["precision"],
                    "recall": m["recall"],
                    "rr": m["rr"],
                }
            )
    return rows


def evaluate_generation(
    questions: list[dict],
    store: DenseStore,
    top_k: int,
    out_path: str | Path,
) -> list[dict]:
    """Generate an answer per question and judge its faithfulness.

    Results are written to ``out_path`` after every question, and
    questions already present in that file are skipped, so an
    interrupted run can be resumed instead of starting over.
    """
    out_path = Path(out_path)
    done: dict[str, dict] = {}
    if out_path.exists():
        try:
            for entry in json.loads(out_path.read_text(encoding="utf-8")):
                done[entry["question"]] = entry
            print(f"resuming generation eval: {len(done)} questions done")
        except Exception:
            done = {}
    results: list[dict] = [done[q["id"]] for q in questions if q["id"] in done]
    for q in questions:
        if q["id"] in done:
            continue
        answer = rag.answer_question(store, q["question"], top_k=top_k)
        faithful, raw_verdict = rag.judge_faithfulness(
            answer.chunks, answer.answer
        )
        lex = rag.lexical_support(answer.chunks, answer.answer)
        entry = {
            "question": q["id"],
            "question_text": q["question"],
            "expected_answer": q["expected_answer"],
            "answer": answer.answer,
            "faithful_judge": bool(faithful),
            "judge_raw_verdict": raw_verdict,
            "lexical_support": round(lex, 3),
            "cited_sources": [
                {"rank": c.rank, "source": c.source, "score": round(c.score, 3)}
                for c in answer.chunks
            ],
        }
        results.append(entry)
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)
        print(
            f"  {q['id']}: faithful={faithful} (judge said: {raw_verdict!r}) "
            f"lexical={lex:.2f} answer={answer.answer[:80]!r}"
        )
    return results


def cluster_embeddings(store: DenseStore, out_dir: Path) -> dict:
    """KMeans over chunk embeddings + PCA scatter plot + top terms."""
    vecs = store.vecs
    km = KMeans(n_clusters=N_CLUSTERS, n_init=10, random_state=42)
    labels = km.fit_predict(vecs)
    pca = PCA(n_components=2, random_state=42)
    pts = pca.fit_transform(vecs)
    sizes = Counter(labels.tolist())

    fig, ax = plt.subplots(figsize=(8, 6))
    scatter = ax.scatter(
        pts[:, 0], pts[:, 1], c=labels, cmap="tab10", s=12, alpha=0.7
    )
    ax.set_title(
        f"Chunk embedding clusters (KMeans k={N_CLUSTERS}, PCA 2-D)\n"
        f"{len(vecs)} chunks, nomic-embed-text 768-d"
    )
    ax.set_xlabel("PC1")
    ax.set_ylabel("PC2")
    legend = ax.legend(*scatter.legend_elements(), title="Cluster")
    ax.add_artist(legend)
    fig.tight_layout()
    fig.savefig(out_dir / "embedding_clusters.png", dpi=150)
    plt.close(fig)

    # Most frequent non-stopword terms per cluster.
    cluster_terms: dict[int, list[str]] = {}
    for label in range(N_CLUSTERS):
        words: Counter = Counter()
        for chunk, lab in zip(store.chunks, labels):
            if lab == label:
                for w in chunk["text"].lower().split():
                    w = w.strip(".,;:!?()[]{}\"'")
                    if (
                        len(w) > 2
                        and w.isalpha()
                        and w not in ENGLISH_STOP_WORDS
                    ):
                        words[w] += 1
        cluster_terms[label] = [w for w, _ in words.most_common(10)]
    return {
        "n_clusters": N_CLUSTERS,
        "cluster_sizes": {int(k): int(v) for k, v in sizes.items()},
        "cluster_top_terms": {int(k): v for k, v in cluster_terms.items()},
        "pca_explained_variance": [round(float(x), 3) for x in pca.explained_variance_ratio_],
    }


def plot_retrieval(df: pd.DataFrame, out_dir: Path) -> None:
    """Bar/line charts for the retrieval ablation."""
    dense = df[df["method"].str.startswith("dense")]
    agg = (
        dense.groupby(["chunk_tokens", "top_k"])[["precision", "recall", "rr"]]
        .mean()
        .reset_index()
    )

    # 1. Metrics at k=5 by chunk size.
    k5 = agg[agg["top_k"] == 5]
    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(k5))
    w = 0.25
    ax.bar(x - w, k5["precision"], w, label="Precision@5")
    ax.bar(x, k5["recall"], w, label="Recall@5")
    ax.bar(x + w, k5["rr"], w, label="MRR@5")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{int(t)} tokens" for t in k5["chunk_tokens"]])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Score")
    ax.set_title("Retrieval quality by chunk size (dense, top-k = 5)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "retrieval_by_chunk_size.png", dpi=150)
    plt.close(fig)

    # 2. MRR vs top-k per chunk size.
    fig, ax = plt.subplots(figsize=(8, 5))
    for ct in CHUNK_SIZES:
        sub = agg[agg["chunk_tokens"] == ct]
        ax.plot(sub["top_k"], sub["rr"], marker="o", label=f"{ct} tokens")
    ax.set_xlabel("top-k")
    ax.set_ylabel("MRR")
    ax.set_ylim(0, 1.05)
    ax.set_title("MRR vs top-k (dense embeddings)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "mrr_vs_topk.png", dpi=150)
    plt.close(fig)

    # 3. Dense vs TF-IDF: MRR@5 per chunk size.
    comp = df[df["top_k"] == 5]
    comp_agg = comp.groupby(["chunk_tokens", "method"])["rr"].mean().unstack()
    fig, ax = plt.subplots(figsize=(8, 5))
    x = np.arange(len(comp_agg))
    w = 0.35
    dense_col = [c for c in comp_agg.columns if c.startswith("dense")][0]
    sparse_col = [c for c in comp_agg.columns if c.startswith("sparse")][0]
    ax.bar(x - w / 2, comp_agg[dense_col], w, label="Dense (nomic-embed-text)")
    ax.bar(x + w / 2, comp_agg[sparse_col], w, label="Sparse (TF-IDF)")
    ax.set_xticks(x)
    ax.set_xticklabels([f"{int(t)} tokens" for t in comp_agg.index])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("MRR@5")
    ax.set_title("Dense vs TF-IDF retrieval (MRR@5)")
    ax.legend()
    fig.tight_layout()
    fig.savefig(out_dir / "dense_vs_tfidf.png", dpi=150)
    plt.close(fig)


def plot_generation(gen: list[dict], out_dir: Path) -> None:
    """Faithfulness summary chart."""
    n = len(gen)
    judge_rate = sum(1 for g in gen if g["faithful_judge"]) / n
    lex_mean = float(np.mean([g["lexical_support"] for g in gen]))
    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(
        ["Faithful (LLM judge)", "Mean lexical support"],
        [judge_rate, lex_mean],
        color=["#2c7fb0", "#7fcdbb"],
    )
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("Fraction")
    ax.set_title(
        f"Answer faithfulness, best config (512 tokens, top-k = 5, n = {n})"
    )
    for i, v in enumerate([judge_rate, lex_mean]):
        ax.text(i, v + 0.03, f"{v:.2f}", ha="center")
    fig.tight_layout()
    fig.savefig(out_dir / "faithfulness.png", dpi=150)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate the RAG system.")
    parser.add_argument("--out-dir", default=str(OUT_DIR))
    args = parser.parse_args()
    out_dir = Path(args.out_dir)
    charts_dir = out_dir / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    print(f"Ollama server: {ollama_client.check_server()}")
    questions = load_qa()
    print(f"QA test set: {len(questions)} questions")
    t0 = time.time()

    # --- Retrieval ablation ---
    all_rows: list[dict] = []
    stores: dict[int, DenseStore] = {}
    for ct in CHUNK_SIZES:
        print(f"dense retrieval, chunk_tokens={ct} ...")
        rows, store = evaluate_dense(questions, ct)
        stores[ct] = store
        all_rows.extend(rows)
    print("sparse TF-IDF baseline, chunk_tokens=256/512/1024 ...")
    for ct in CHUNK_SIZES:
        all_rows.extend(evaluate_tfidf(questions, ct))
    df = pd.DataFrame(all_rows)
    df.to_csv(out_dir / "metrics.csv", index=False)

    agg = (
        df.groupby(["method", "chunk_tokens", "top_k"])[
            ["precision", "recall", "rr"]
        ]
        .mean()
        .reset_index()
        .round(3)
    )
    with open(out_dir / "metrics.md", "w", encoding="utf-8") as f:
        f.write("# Retrieval evaluation (mean over 25 QA questions)\n\n")
        f.write(
            "Relevance: a chunk counts as relevant if it contains at least "
            "one of the question's key phrases "
            "(see data/qa/qa_test_set.json).\n\n"
        )
        f.write(df_to_markdown(agg))
        f.write("\n")
    print(agg.to_string(index=False))

    # Questions with no relevant chunk in a configuration (diagnostic).
    for ct in CHUNK_SIZES:
        store = stores[ct]
        zero = [
            q["id"]
            for q in questions
            if not relevant_positions(store.chunks, q["key_phrases"])
        ]
        print(f"chunk_tokens={ct}: questions with zero relevant chunks: {zero}")

    # --- Best configuration (highest MRR at k=5, dense) ---
    dense5 = agg[(agg["method"].str.startswith("dense")) & (agg["top_k"] == 5)]
    best_row = dense5.loc[dense5["rr"].idxmax()]
    best_chunk = int(best_row["chunk_tokens"])
    print(f"best dense config at k=5: {best_chunk} tokens (MRR={best_row['rr']:.3f})")

    # --- Generation + faithfulness on the best config ---
    print(f"generation evaluation on {best_chunk} tokens, top-k={BEST_K} ...")
    gen = evaluate_generation(
        questions, stores[best_chunk], BEST_K, out_dir / "generation_eval.json"
    )
    judge_rate = sum(1 for g in gen if g["faithful_judge"]) / len(gen)
    lex_mean = float(np.mean([g["lexical_support"] for g in gen]))
    print(f"faithful (LLM judge): {judge_rate:.2f} "
          f"({sum(1 for g in gen if g['faithful_judge'])}/{len(gen)})")
    print(f"mean lexical support: {lex_mean:.2f}")

    # --- Embedding clustering (512-token index) ---
    print("KMeans clustering of 512-token chunk embeddings ...")
    cluster_info = cluster_embeddings(stores[512], charts_dir)
    print(f"cluster sizes: {cluster_info['cluster_sizes']}")
    print(f"cluster top terms: {cluster_info['cluster_top_terms']}")

    # --- Plots ---
    plot_retrieval(df, charts_dir)
    plot_generation(gen, charts_dir)
    print(f"charts written to {charts_dir}")

    # --- Summary ---
    summary = {
        "n_questions": len(questions),
        "retrieval_table": agg.to_dict(orient="records"),
        "best_dense_config": {
            "chunk_tokens": best_chunk,
            "top_k": BEST_K,
            "precision": round(float(best_row["precision"]), 3),
            "recall": round(float(best_row["recall"]), 3),
            "mrr": round(float(best_row["rr"]), 3),
        },
        "generation": {
            "config": f"{best_chunk} tokens, top-k={BEST_K}",
            "faithful_judge_rate": round(judge_rate, 3),
            "faithful_count": sum(1 for g in gen if g["faithful_judge"]),
            "mean_lexical_support": round(lex_mean, 3),
        },
        "clustering": cluster_info,
        "eval_seconds": round(time.time() - t0, 1),
    }
    with open(out_dir / "results_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=1)
    print(f"evaluation finished in {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()
