# SpongeBob RAG: A Retrieval-Augmented Question-Answering System over CMPE Course Materials, with Retrieval Evaluation

**Authors:** Weihao Fu, Ngan Nhu Ly (Team SpongeBob)
**Course:** CMPE-255 Data Mining, Fall 2026, San Jose State University

## Abstract

We build a retrieval-augmented generation (RAG) system that answers
questions over the team's CMPE course materials (CMPE-256 and CMPE-272
lecture decks, workshops and notes: 35 documents, about 247,000 words).
The system ingests the PDFs, splits them into overlapping chunks,
embeds them with a local embedding model, retrieves the top-k passages
with a FAISS cosine-similarity index, and asks a local large language
model to answer only from the retrieved passages, with citations.
We evaluate the system on a 25-question test set written from passages
actually present in the corpus, measuring retrieval precision, recall
and mean reciprocal rank across chunk sizes (256 / 512 / 1024 tokens),
top-k values (3 / 5 / 10) and a TF-IDF baseline, and judging the
faithfulness of generated answers. The best retrieval configuration is
dense embeddings with 256-token chunks (MRR 0.648 at top-k = 5 and
0.676 at top-k = 10; precision 0.208 and recall 0.629 at top-k = 5),
beating both larger chunks and the TF-IDF baseline. Generated answers
are grounded in the retrieved passages (mean lexical support 0.83; the
answer contains on average two thirds of the expected answer's content
words), while the small local LLM judge proved unreliable and is
reported with that caveat. The full system is a runnable Streamlit app
with a re-trainable index, and all code, data, evaluation results and
charts are in the public project repository.

## 1. Introduction

Course materials accumulate faster than any student can search them.
Across two semesters of CMPE courses, the team's own folder holds
dozens of lecture decks — hundreds of thousands of words — and a
plain keyword search cannot answer a question such as "What is
CRISP-DM?" with a short, sourced answer. Retrieval-augmented
generation (RAG) addresses exactly this gap: a retriever finds the
relevant passages and a language model composes an answer grounded in
them, with citations the reader can check.

This project builds such a system end to end and, more importantly,
measures it. A RAG system that is never evaluated is a demo, not an
engineering result. We therefore built a 25-question test set from
passages actually present in the corpus, defined a reproducible
relevance rule, and compared chunk sizes, top-k values and a classical
TF-IDF baseline on precision, recall and mean reciprocal rank (MRR).
We also judge whether the generated answers stay faithful to the
retrieved passages, and we cluster the chunk embeddings to inspect
what the corpus is about.

Our contributions are: (1) a working, locally-run RAG system over
real course materials, with a Streamlit demo app; (2) a reproducible
retrieval evaluation with an ablation over chunk size, top-k and
dense vs sparse retrieval; (3) a faithfulness evaluation of generated
answers; (4) an embedding-cluster analysis of the corpus. All code was
written from scratch for this project, and every number in this report
comes from an actual run (see `results/`).

## 2. Related Work

Retrieval-augmented generation was introduced by Lewis et al. (2020),
who combined a dense retriever with a sequence-to-sequence generator
so the model could consult external text instead of relying only on
its weights. Dense passage retrieval (Karpukhin et al., 2020) showed
that learned dense embeddings beat sparse term matching on
question-answering retrieval, and the RAG survey by Gao et al. (2023)
systematised the design space (chunking, retrieval, generation) that
our system follows. Evaluation of RAG systems is itself an active
area; a 2025 survey of RAG evaluation (arXiv:2504.14891) catalogues
retrieval metrics (precision, recall, MRR), generation faithfulness
and the benchmarks used to measure them, and it motivates our choice
of metrics here. Our embedding model, nomic-embed-text (Nussbaum et
al., 2024), is a openly available text embedding model; our vector
store is FAISS (Johnson et al., 2019), whose exact inner-product index
gives cosine similarity over normalised vectors. The sparse baseline,
TF-IDF, goes back to Jones (1972). For clustering we use KMeans
(Lloyd, 1982). Methodologically the project follows CRISP-DM
(Chapman et al., 2000). Unlike the surveyed work, which evaluates on
public benchmarks, we evaluate on a small, private corpus (our own
course materials) with a hand-built test set — a realistic setting
for a course project and for the interview showcase this system is
also meant to be.

## 3. Data

The corpus is the team's CMPE course materials on disk
(`~/workspace/course-materials/`): CMPE-256 sessions 1–9 (lecture
decks, workshops, hackathon notes) and CMPE-272 lectures, workshops,
transcripts and study guides. The CMPE-255 folder on disk was empty,
so no CMPE-255 decks are in the corpus — a limitation we state
plainly. Text was extracted with `pdftotext -layout` (plus a few
plain `.txt`/`.md` files copied verbatim): 41 files, 247,275 words.

Cleaning and de-duplication (`src/ingest.py`) kept 35 documents:
skipped were 1 scanned PDF with no text layer, 2 near-empty notes,
1 exact duplicate deck filed twice, and 1 near-duplicate deck (word-set
Jaccard similarity above 0.95). Largest sources are the CMPE-272
TECCOL-2982 document (15,955 words), the CMPE-256 clustering session
(14,964 words) and the CMPE-272 lecture transcripts (about 14,300
words each). The text is slide-style: short lines, headings and
bullets; tables and figures are mostly lost in extraction, and there
are no labels — relevance for evaluation had to be defined by the
team (Section 5).

Preprocessing for the model: sentences are packed into overlapping
chunks at three target sizes (256 / 512 / 1024 tokens, tokens
estimated as words / 0.75, 50 tokens of overlap), giving 1522 / 688 /
336 chunks. Chunks are embedded with `nomic-embed-text` (768
dimensions) and stored in a FAISS index together with the chunk text
and source file.

## 4. Methods

**Pipeline.** (1) Ingest: extract, clean, de-duplicate, chunk.
(2) Index: embed chunks, L2-normalise, build a FAISS `IndexFlatIP`
index (exact inner product = cosine similarity). (3) Retrieve: embed
the question, return the top-k chunks. (4) Generate: prompt the local
Llama 3.2 model (temperature 0) with the retrieved passages only,
instructed to answer in 2–4 sentences, cite each factual sentence as
[1], [2], …, and to say "I don't know based on the provided course
materials" when the context does not contain the answer.

**Baselines and alternatives.** A TF-IDF sparse retriever over the
same 512-token chunks is the classical baseline. The ablation varies
chunk size (256 / 512 / 1024), top-k (3 / 5 / 10) and the retriever
(dense vs sparse). We considered a cross-encoder re-ranker and a
larger generation model but rejected both: the VM is CPU-only with
about 1 GB of free RAM, and the extra latency would not change the
conclusions of the comparison.

**Why these choices are right for the problem.** Dense embeddings
capture paraphrase (a question rarely repeats the slide's exact
words); FAISS exact search keeps retrieval exact and reproducible;
temperature 0 makes generation deterministic so the evaluation can be
re-run; chunking by whole sentences preserves the slide's phrasing,
and overlap protects facts that straddle a chunk boundary.

**Evaluation design.** A 25-question test set
(`data/qa/qa_test_set.json`) was written from passages actually
present in the corpus; each question has an expected answer, a source
file and distinctive key phrases. Relevance rule (mechanical,
reproducible): a chunk is relevant to a question if it contains at
least one of the question's key phrases (case-insensitive substring
match). This is conservative — a chunk can answer a question without
containing the exact phrase — so reported recall is a lower bound.
Metrics are precision@k, recall@k and MRR at k = 3 / 5 / 10.
Generation faithfulness is judged twice: an LLM-as-judge call (is
every claim in the answer supported by the retrieved passages?) and a
deterministic lexical-support score (fraction of the answer's content
words appearing in the retrieved chunks). Embedding structure is
inspected with KMeans (k = 6) over the 512-token chunk embeddings,
visualised with PCA.

## 5. Experiments and Results

All numbers are means over the 25-question test set unless stated
otherwise. The full tables are in `results/metrics.md` and
`results/metrics.csv`; per-question answers are in
`results/generation_eval.json`.

### 5.1 Retrieval: chunk size

![Retrieval quality by chunk size](results/charts/retrieval_by_chunk_size.png)

At top-k = 5, dense retrieval gives MRR 0.648 (256 tokens), 0.459
(512 tokens) and 0.636 (1024 tokens); precision@5 is 0.208 / 0.152 /
0.192 and recall@5 is 0.629 / 0.528 / 0.705. The pattern is not
monotonic: 256-token chunks win, 1024-token chunks are close second,
and 512-token chunks are clearly worst. Our reading is that slide
decks are the cause — a 256-token chunk usually stays inside one
slide, a 1024-token chunk covers a whole slide section, but a
512-token chunk often straddles a slide boundary and mixes two
topics, diluting the embedding. The best single configuration overall
is 256 tokens at top-k = 10 (MRR 0.676, recall 0.856).

### 5.2 Retrieval: top-k and dense vs sparse

![MRR vs top-k](results/charts/mrr_vs_topk.png)

![Dense vs TF-IDF](results/charts/dense_vs_tfidf.png)

MRR rises with top-k for every configuration (256 tokens: 0.640 →
0.648 → 0.676 for k = 3 / 5 / 10; 512 tokens: 0.433 → 0.459 → 0.483;
1024 tokens: 0.620 → 0.636 → 0.642), and recall@10 reaches 0.856
(dense, 256 tokens) and 0.885 (TF-IDF, 1024 tokens) — the highest
recall in the table. Precision falls mechanically as k grows, because
each question has only 1–2 relevant chunks (mean 1.6 at 512 tokens),
so precision@5 is capped at about 0.32.

Dense embeddings beat TF-IDF at 256 tokens (MRR@5 0.648 vs 0.550) and
at 1024 tokens (0.636 vs 0.490), but TF-IDF wins at 512 tokens
(0.527 vs 0.459). On this keyword-heavy slide corpus, with an
exact-phrase relevance rule, the classical baseline is genuinely
competitive; best-vs-best, dense-256 (0.648) still beats TF-IDF-256
(0.550).

### 5.3 Generation faithfulness

![Faithfulness](results/charts/faithfulness.png)

On the best configuration (256 tokens, top-k = 5), the 25 generated
answers score: LLM-judge faithful 8/25 (0.32), mean lexical support
0.83, mean expected-answer overlap 0.67, and 11/25 answers contain a
key phrase verbatim. The judge number must be read with care: the
judge is the same small local model (Llama 3.2 3B) that generated the
answers, and it returned NO for verbatim-correct answers — Q06
(CRISP-DM definition), Q12 (DBSCAN / mean-shift / affinity
propagation), Q13 (ranking module), Q16, Q19 and Q20 all have
expected-answer overlap 1.00 and were still judged NO. The judge rate
(0.32) therefore understates faithfulness. The deterministic signals
are more trustworthy: on average 83% of an answer's content words
appear in the retrieved chunks, and the answer contains two thirds of
the expected answer's content words. Ten of the 25 answers have
expected-answer overlap 1.00.

Good answers include Q02 (lift formula, exact), Q05 (cosine
similarity, exact) and Q14 (searching module, exact). Real failures
are discussed in Section 5.5.

### 5.4 Embedding clusters

![Embedding clusters](results/charts/embedding_clusters.png)

KMeans (k = 6) over the 688 embeddings of the 512-token index, shown
in PCA 2-D (which explains only 15.2% of the variance: PC1 8.7%, PC2
6.5%, as expected for 768-d vectors):

| cluster | size | top terms | interpretation |
| --- | --- | --- | --- |
| 2 | 200 | engineering, data, state, university, jose, san, chandrasekar, vuppalapati, professor, cmpe | slide headers / title blocks |
| 0 | 129 | data, enterprise, software, service, application, business, process, management, integration, project | CMPE-272 enterprise software |
| 4 | 119 | network, data, access, service, file, routing, use, protocol, snmp | networking / SNMP (CMPE-272) |
| 1 | 98 | agent, azure, agents, data, foundry, service, model, microsoft, tools, openai | AI agents on Azure (CMPE-256) |
| 5 | 83 | andrew, bond, right, like, know, things, want, gonna, just, going | spoken lecture transcripts |
| 3 | 59 | cisco, public, reserved, rights, affiliates, webex, meeting, video, edge, expressway | Cisco/Webex hackathon material |

The clusters recover the corpus structure: boilerplate headers form
the largest cluster, and the two courses separate cleanly (enterprise
software and networking vs AI agents), with transcripts and
vendor-specific hackathon material as their own groups.

### 5.5 Failure modes

- **Retrieval precision is low by construction.** Each question has
  1–2 relevant chunks, so precision@5 cannot exceed about 0.32. The
  relevance rule is exact-phrase based, so a chunk that answers a
  question in different words is not counted; recall is a lower bound.
- **Elaboration beyond the context (Q07, k-means).** The answer
  correctly starts by grouping points into k clusters, then adds
  E-step / M-step (expectation–maximisation) machinery that belongs
  to EM, not k-means, and is not in the context.
- **Answering a nearby question (Q09, Apriori principle).** The
  answer describes generating frequent itemsets and association rules
  instead of the principle itself (eliminating candidate itemsets
  without counting support).
- **Wrong passage (Q22, silhouette analysis).** The model answered
  "Measuring Cluster Validity Via Correlation" instead of silhouette
  analysis.
- **Judge noise.** As Section 5.3 shows, the small-model judge
  contradicts the deterministic signals on verbatim-correct answers.
- **Generation artefact.** In one answer (Q06) the model echoed the
  context's source lines ("[1] (source: ...)") into its answer text.
  Harmless, but it shows the prompt format leaking into the output.
- **Corpus and compute limits.** No CMPE-255 decks in the corpus;
  a 25-question test set; small CPU-only models (Llama 3.2 3B,
  nomic-embed-text 137M); first model load takes about 40 seconds.

## 6. Conclusion

We built a working, locally-run RAG question-answering system over
our CMPE course materials and measured it instead of only demoing it.
The best retrieval configuration is dense embeddings with 256-token
chunks (MRR 0.648 at top-k = 5, 0.676 at top-k = 10), and chunk size
turned out to matter more than top-k: 512-token chunks were the worst
of the three sizes, and the classical TF-IDF baseline beat dense
retrieval at that size. Generated answers are usually grounded in the
retrieved passages (mean lexical support 0.83; two thirds of the
expected answer's content words on average), but the small local
judge is unreliable and the model has real failure modes — elaborating
beyond the context, answering a nearby question, and occasionally
picking the wrong passage. Limitations: the corpus has no CMPE-255
decks, the test set is small (25 questions), relevance is defined by
exact key phrases, and the models are small and CPU-only. Future work:
add the missing CMPE-255 decks, grow the test set, add a hybrid dense
+ sparse retriever and a re-ranker, and evaluate with a larger judge
sample. What we learned: on slide decks, retrieval quality is decided
by chunking, not by the generator — and a small-model judge needs to
be checked against deterministic signals before its verdicts are
believed.

## References

- Chapman, P., Clinton, J., Kerber, R., Khabaza, T., Reinartz, T.,
  Shearer, C., & Wirth, R. (2000). CRISP-DM 1.0: Step-by-step data
  mining guide. SPSS.
- Gao, Y., Xiong, Y., Gao, X., Jia, K., Pan, J., Bi, Y., ... & Wang,
  H. (2023). Retrieval-augmented generation for large language models:
  A survey. arXiv:2312.10997.
- Johnson, J., Douze, M., & Jégou, H. (2019). Billion-scale similarity
  search with GPUs. IEEE Transactions on Big Data, 7(3), 535–547.
  (FAISS.)
- Jones, K. S. (1972). A statistical interpretation of term
  specificity and its application in retrieval. Journal of
  Documentation, 28(1), 11–21. (TF-IDF.)
- Karpukhin, V., Oguz, B., Min, S., Lewis, P., Wu, L., Edunov, S.,
  Chen, D., & Yih, W. (2020). Dense passage retrieval for open-domain
  question answering. EMNLP 2020.
- Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V.,
  Goyal, N., ... & Kiela, D. (2020). Retrieval-augmented generation
  for knowledge-intensive NLP tasks. NeurIPS 2020.
- Lloyd, S. (1982). Least squares quantization in PCM. IEEE
  Transactions on Information Theory, 28(2), 129–137. (KMeans.)
- Nussbaum, Z., Morris, J. X., Dudley, B., & Yates, A. (2024).
  Nomic Embed: Training a reproducible long context text embedder.
  arXiv:2402.01613.
- RAG evaluation survey (2025). arXiv:2504.14891.
