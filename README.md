# SpongeBob RAG — Course Materials Q&A

CMPE-255 Data Mining final project (Fall 2026) — Team SpongeBob:
**Weihao Fu, Ngan Nhu Ly**.

A retrieval-augmented question-answering system over the team's CMPE
course materials, with a systematic retrieval evaluation. Ask a question
in plain English and get a short answer grounded in the lecture slides,
with citations to the passages it came from.

Everything runs locally: `nomic-embed-text` embeddings, FAISS retrieval,
Llama 3.2 generation via Ollama. No paid APIs.

**Demo video:** https://youtu.be/PAoz-kLGEwE

## Architecture

```
Course PDFs / notes
    │  pdftotext extraction, cleaning, de-duplication
    ▼
Sentence-packed chunks (256 / 512 / 1024 tokens, 50-token overlap)
    │  nomic-embed-text (768-d, local Ollama)
    ▼
FAISS IndexFlatIP  (= cosine similarity)          TF-IDF baseline
    │  top-k retrieval
    ▼
Llama 3.2 (local Ollama, temperature 0)
    │  answers ONLY from retrieved passages, with [n] citations
    ▼
Streamlit demo app  +  evaluation harness
```

## Corpus

- Source: the course materials in `~/workspace/course-materials/`
  (CMPE-256 sessions 1–9 and CMPE-272 lectures, workshops, transcripts,
  study guides). The CMPE-255 folder on disk was empty, so the corpus
  is the CMPE-256 + CMPE-272 material actually present.
- 41 extracted text files, 247,275 words. After cleaning and
  de-duplication: **35 documents** kept (5 skipped: 1 scanned PDF with
  no text layer, 2 near-empty notes, 1 exact duplicate deck, 1
  near-duplicate deck).
- Chunks: 1522 at 256 tokens, 688 at 512 tokens, 336 at 1024 tokens.
- Extracted text is committed under `data/raw_text/`; the per-file
  manifest lives in each `data/index/index_*/manifest.json`.

## Quickstart

Prerequisites: Python 3.12, [Ollama](https://ollama.com) with the
models `llama3.2` and `nomic-embed-text` pulled (`ollama pull
llama3.2 nomic-embed-text`).

```bash
# 1. Start the local Ollama server (no-op if already running)
bash scripts/start_ollama.sh

# 2. Create the environment and install dependencies
python -m venv .venv
.venv/bin/pip install -r requirements.txt

# 3. Build the default index (256-token chunks, the best-performing config)
.venv/bin/python scripts/build_index.py --chunk-tokens 256 --overlap-tokens 50

# 4. Run the demo app
.venv/bin/streamlit run app.py
```

Then open the Streamlit URL, type a question (e.g. "What is
CRISP-DM?"), and read the cited answer with its source passages.

## Retrain / re-index / infer

- **Re-index (retrain the retrieval side):** re-run the build for any
  chunk size; the script checkpoints after every batch and resumes if
  interrupted:
  ```bash
  .venv/bin/python scripts/build_index.py --chunk-tokens 256 --overlap-tokens 50
  .venv/bin/python scripts/build_index.py --chunk-tokens 1024 --overlap-tokens 50
  ```
  To index new documents, drop their extracted `.txt` into
  `data/raw_text/` and rebuild.
- **Infer (ask questions):** use the app (`streamlit run app.py`) or
  the Python API:
  ```python
  from src.vector_store import DenseStore
  from src import rag
  store = DenseStore.load("data/index/index_256")
  ans = rag.answer_question(store, "What is CRISP-DM?", top_k=5)
  print(ans.answer)
  ```
- **Re-run the evaluation:** `.venv/bin/python scripts/evaluate.py`
  (needs all three indexes; writes `results/`).

## Evaluation (summary)

Full numbers: `results/results_summary.md`, `results/metrics.md`,
`results/metrics.csv`, charts in `results/charts/`.

- **Test set:** 25 questions written from passages actually present in
  the corpus (`data/qa/qa_test_set.json`), each with an expected
  answer, source file and key phrases. Relevance rule (mechanical and
  reproducible): a chunk counts as relevant if it contains at least one
  of the question's key phrases. The rule is conservative, so recall
  is a lower bound.
- **Retrieval ablation:** dense embeddings (nomic-embed-text) at chunk
  sizes 256 / 512 / 1024 tokens × top-k 3 / 5 / 10, plus a TF-IDF
  sparse baseline at all three sizes.
- **Headline result: dense embeddings with 256-token chunks win.**
  MRR 0.648 at top-k = 5 (precision 0.208, recall 0.629) and 0.676 at
  top-k = 10. Chunk size is not monotonic: 256 (0.648) > 1024 (0.636) >
  512 (0.459) at k=5. TF-IDF beats dense at 512 tokens (MRR@5 0.527
  vs 0.459) but loses at 256 (0.550) and 1024 (0.490).
- **Generation:** on the best configuration (256 tokens, top-k = 5),
  the LLM judge marked 8/25 answers faithful (0.32) — but the judge
  is the same small local model and returned NO for verbatim-correct
  answers (Q06, Q12, Q13, Q16, Q19, Q20), so that number understates
  faithfulness. Deterministic signals: mean lexical support 0.83,
  mean expected-answer overlap 0.67, 11/25 answers contain a key
  phrase verbatim. Real failure modes (Q07 EM confusion, Q09
  misdirected answer, Q22 wrong passage) are documented in
  `results/results_summary.md` and `REPORT.md`.
- **Embedding analysis:** KMeans (k = 6) over the 512-token chunk
  embeddings, visualised with PCA. The clusters recover the corpus
  structure: slide headers (200 chunks), CMPE-272 enterprise software
  (129), networking/SNMP (119), AI agents on Azure (98), spoken
  lecture transcripts (83), Cisco/Webex hackathon material (59).

## CRISP-DM methodology

The project follows CRISP-DM; see `docs/CRISP-DM.md` for the
phase-by-phase mapping (business understanding, data understanding,
data preparation, modeling, evaluation, deployment) with the artefact
produced in each phase.

## Project structure

```
app.py                    Streamlit demo app (query box, cited answer, sources)
src/
  ollama_client.py        stdlib-only Ollama HTTP client (embed + generate)
  ingest.py               load / clean / de-duplicate / chunk the corpus
  vector_store.py         FAISS dense store + TF-IDF sparse baseline
  rag.py                  retrieve + generate with citations, faithfulness judge
scripts/
  build_index.py          build a FAISS index for one chunking config
  evaluate.py             retrieval ablation + generation eval + plots
  start_ollama.sh         start the local Ollama server if needed
data/
  raw_text/               extracted corpus text (41 files)
  qa/qa_test_set.json     25 grounded questions + relevance key phrases
  index/index_*/          FAISS index + embeddings + chunks + manifest
results/                  metrics, charts, generation eval, summary
docs/CRISP-DM.md          methodology mapping
REPORT.md                 project report (rubric structure)
SLIDES_OUTLINE.md         slide-by-slide plan for the demo video
```

## Known limitations (honest)

- The corpus has no CMPE-255 lecture decks (the folder on disk was
  empty); it covers CMPE-256 and CMPE-272 materials.
- The relevance rule is exact-phrase based, so a chunk that answers a
  question in different words is not counted — reported recall is a
  lower bound.
- The QA test set is small (25 questions) and written by the team.
- Models are small and CPU-only (Llama 3.2 3B, nomic-embed-text
  137M); generation is slow on first load (~40 s) and then fast.
- The `ollama` PyPI package is intentionally not used: in this VM the
  process environment carries HTTP(S)_PROXY variables that make its
  httpx client fail at import. `src/ollama_client.py` uses only the
  standard library instead.

## Reproducibility notes

- All code in this repository was written from scratch for this
  project. No existing Colab or notebook content was copied.
- Fixed seeds where applicable (KMeans/PCA `random_state=42`);
  generation uses temperature 0. Embedding calls go through the
  local Ollama server, so results depend on the pinned models
  (`llama3.2`, `nomic-embed-text:latest`).
