"""Build a dense FAISS index for one chunking configuration.

Usage (from the project root, with the project venv active):
    python scripts/build_index.py --chunk-tokens 512 --overlap-tokens 50
    python scripts/build_index.py --chunk-tokens 256 --overlap-tokens 50
    python scripts/build_index.py --chunk-tokens 1024 --overlap-tokens 50

The index, the normalised embeddings and the chunk metadata are written
to ``data/index/index_<chunk_tokens>/`` together with a ``manifest.json``
recording the corpus files used, the chunking parameters and the chunk
count, so any index can be rebuilt exactly (retrain / re-index).

Embedding is slow on this CPU-only VM, so progress is checkpointed:
after every batch the embeddings so far are saved to
``_partial_embeddings.npy``. Re-running the same command resumes from
the checkpoint instead of starting over.

Requirements: the Ollama server must be running
(``bash scripts/start_ollama.sh``) with the ``nomic-embed-text`` model.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src import ollama_client
from src.ingest import chunk_corpus, chunks_to_json, load_documents
from src.vector_store import DenseStore

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw_text"
INDEX_DIR = ROOT / "data" / "index"
BATCH = 16


def main() -> None:
    parser = argparse.ArgumentParser(description="Build a FAISS index.")
    parser.add_argument("--chunk-tokens", type=int, default=512)
    parser.add_argument("--overlap-tokens", type=int, default=50)
    parser.add_argument("--raw-dir", default=str(RAW_DIR))
    parser.add_argument("--out-dir", default=None)
    parser.add_argument("--batch-size", type=int, default=BATCH)
    args = parser.parse_args()

    print(f"Ollama server: {ollama_client.check_server()}", flush=True)
    out_dir = (
        Path(args.out_dir)
        if args.out_dir
        else INDEX_DIR / f"index_{args.chunk_tokens}"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    partial_vecs = out_dir / "_partial_embeddings.npy"
    partial_meta = out_dir / "_partial_meta.json"

    t0 = time.time()
    documents, manifest = load_documents(args.raw_dir)
    kept = [m for m in manifest if m["status"] == "kept"]
    skipped = [m for m in manifest if m["status"] != "kept"]
    print(
        f"corpus: {len(documents)} documents kept, "
        f"{len(skipped)} skipped, "
        f"{sum(d['text'].count(' ') + 1 for d in documents):,} words",
        flush=True,
    )
    for entry in skipped:
        print(f"  skipped {entry['source']}: {entry['status']}", flush=True)

    chunks = chunk_corpus(documents, args.chunk_tokens, args.overlap_tokens)
    print(
        f"chunking: {len(chunks)} chunks at {args.chunk_tokens} tokens "
        f"(overlap {args.overlap_tokens})",
        flush=True,
    )
    chunk_ids = [c.chunk_id for c in chunks]

    # Resume from a previous interrupted run, if the chunk list matches.
    vectors: list[list[float]] = []
    start_idx = 0
    if partial_vecs.exists() and partial_meta.exists():
        try:
            meta = json.loads(partial_meta.read_text(encoding="utf-8"))
            saved = np.load(partial_vecs)
            if (
                meta.get("chunk_ids") == chunk_ids[: meta.get("n_done", 0)]
                and saved.shape[0] == meta.get("n_done", 0)
            ):
                vectors = saved.tolist()
                start_idx = len(vectors)
                print(
                    f"resuming: {start_idx}/{len(chunks)} chunks already "
                    f"embedded",
                    flush=True,
                )
            else:
                print(
                    "partial embeddings do not match this chunk list; "
                    "starting over",
                    flush=True,
                )
        except Exception as exc:  # corrupt partial files: start over
            print(f"could not resume ({exc}); starting over", flush=True)
            vectors = []
            start_idx = 0

    print(
        f"embedding {len(chunks) - start_idx} remaining chunks with "
        f"nomic-embed-text ...",
        flush=True,
    )
    texts = [c.text for c in chunks]
    for start in range(start_idx, len(texts), args.batch_size):
        batch = texts[start : start + args.batch_size]
        vectors.extend(ollama_client.embed_texts(batch))
        np.save(partial_vecs, np.asarray(vectors, dtype=np.float32))
        with open(partial_meta, "w", encoding="utf-8") as f:
            json.dump(
                {"n_done": len(vectors), "chunk_ids": chunk_ids[: len(vectors)]},
                f,
            )
        print(f"  embedded {len(vectors)}/{len(texts)}", flush=True)
    embeddings = np.asarray(vectors, dtype=np.float32)
    print(f"embeddings: {embeddings.shape}", flush=True)

    store = DenseStore(chunks_to_json(chunks), embeddings)
    store.save(out_dir)
    partial_vecs.unlink(missing_ok=True)
    partial_meta.unlink(missing_ok=True)
    manifest_out = {
        "chunk_tokens": args.chunk_tokens,
        "overlap_tokens": args.overlap_tokens,
        "embedding_model": "nomic-embed-text",
        "embedding_dim": int(embeddings.shape[1]),
        "n_documents": len(documents),
        "n_chunks": len(chunks),
        "total_words": sum(d["text"].count(" ") + 1 for d in documents),
        "build_seconds": round(time.time() - t0, 1),
        "files": manifest,
    }
    with open(out_dir / "manifest.json", "w", encoding="utf-8") as f:
        json.dump(manifest_out, f, ensure_ascii=False, indent=1)
    print(f"index saved to {out_dir} in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
