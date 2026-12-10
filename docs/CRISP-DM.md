# CRISP-DM Methodology — SpongeBob RAG

This project follows CRISP-DM (Cross-Industry Standard Process for Data
Mining). Each phase below names what was done and where the artefact
lives in this repository.

## 1. Business Understanding

- **Goal.** Build a question-answering system over the team's own CMPE
  course materials (CMPE-256 and CMPE-272 lectures, workshops and
  notes), so a student can ask a question in plain English and get a
  short answer grounded in the slides, with citations.
- **Success criteria (decided up front).**
  - Retrieval: precision@k, recall@k and MRR on a 25-question test set
    with known answers grounded in the corpus.
  - Generation: answers faithful to the retrieved passages (LLM judge
    + lexical support).
  - A working demo app anyone can run and re-index.
- **Constraints.** Local-only models (no paid APIs), CPU-only VM,
  deadline 2026-12-13.

## 2. Data Understanding

- **Corpus inventory** (`data/raw_text/`, see `data/index/index_512/manifest.json`):
  41 extracted text files from `~/workspace/course-materials/`
  (CMPE-256 and CMPE-272; the CMPE-255 folder on disk was empty).
  Total 247,275 words.
- **Exploration findings.**
  - 5 files unusable as retrieval sources: 1 with no text layer
    (scanned images), 2 near-empty notes, 1 exact duplicate deck filed
    twice, 1 near-duplicate deck (99%+ word overlap).
  - 35 documents kept. Largest sources: CMPE-272 TECCOL-2982
    (15,955 words), CMPE-256 clustering session (14,964 words),
    CMPE-272 lecture transcripts (~14,300 words each).
  - Text is slide-style: short lines, headings, bullets, some
    tables/figures lost in extraction. No labels; relevance had to be
    defined by the team (see phase 5).

## 3. Data Preparation

- **Extraction.** `pdftotext -layout` for PDFs; plain `.txt`/`.md`
  files copied verbatim. (Script: the extraction commands are recorded
  in `README.md`; extracted text is committed under `data/raw_text/`.)
- **Cleaning** (`src/ingest.py`): whitespace normalisation, dropping
  fragment-only lines, dropping files under 50 words.
- **De-duplication.** Exact-duplicate removal by normalised-text hash;
  near-duplicate removal by word-set Jaccard similarity >= 0.95.
- **Chunking.** Sentences packed into overlapping chunks at three
  target sizes — 256 / 512 / 1024 tokens (tokens estimated as
  words / 0.75), 50 tokens of overlap — to support the ablation study.
  Result: 1522 / 688 / 336 chunks.
- **Embeddings.** `nomic-embed-text` (768-d, local Ollama) for the
  dense index; TF-IDF over the same chunks as the classical baseline.

## 4. Modeling

- **Retriever.** FAISS `IndexFlatIP` over L2-normalised embeddings
  (= cosine similarity), top-k search. Baseline: TF-IDF cosine.
- **Generator.** Local Llama 3.2 (Ollama), temperature 0, instructed
  to answer only from the retrieved passages and to cite them as [1],
  [2], ...; "I don't know based on the provided course materials"
  when the context does not contain the answer.
- **Embedding analysis.** KMeans (k = 6) over the 512-token chunk
  embeddings, visualised with PCA (see `results/charts/`).
- **Alternatives considered** (ablation, see `results/`): chunk sizes,
  top-k values, dense vs sparse retrieval.

## 5. Evaluation

- **Test set** (`data/qa/qa_test_set.json`): 25 questions written by
  the team from passages actually present in the corpus, each with an
  expected answer, the source file, and distinctive key phrases.
- **Relevance rule (mechanical, reproducible).** A chunk is relevant
  to a question if it contains at least one of the question's key
  phrases. Conservative: a chunk can answer a question without
  containing the exact phrase, so reported recall is a lower bound.
- **Metrics** (`results/metrics.csv`, `results/metrics.md`):
  precision@k, recall@k, MRR for k = 3 / 5 / 10 across all
  configurations; faithfulness of generated answers (LLM judge +
  lexical support).
- **Findings.** See `results/results_summary.md` and `REPORT.md`.
  Headline results and the winning configuration are reported with
  real numbers from the runs — no numbers are invented.

## 6. Deployment

- **Demo app** (`app.py`): Streamlit app — type a question, get a
  cited answer plus the retrieved passages and their scores.
  Runs against the local Ollama server; see `README.md` for the
  commands.
- **Reproducibility.** `scripts/build_index.py` rebuilds any index
  configuration from scratch (retrain / re-index);
  `scripts/evaluate.py` re-runs the whole evaluation; every index
  ships with a `manifest.json`.
- **Deliverables.** Public GitHub repo with `README.md`, the code,
  the app, the evaluation results and charts, the report (`REPORT.md`)
  and the demo video + slides (video/slides are recorded and built by
  the team; the slide plan is `SLIDES_OUTLINE.md`).
