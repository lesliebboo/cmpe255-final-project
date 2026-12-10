# Evaluation results — SpongeBob RAG

All numbers below come from actual runs (`scripts/evaluate.py` +
`scripts/answer_correctness.py`). Nothing here is invented. Raw
per-question rows: `metrics.csv` (retrieval) and
`generation_eval.json` (generation). Charts: `charts/`.

## Corpus

- 41 extracted text files, 247,275 words; 35 documents kept after
  cleaning and de-duplication (5 skipped: 1 scanned PDF with no text
  layer, 2 near-empty notes, 1 exact duplicate, 1 near-duplicate).
- Chunks: 1522 at 256 tokens, 688 at 512 tokens, 336 at 1024 tokens
  (50 tokens of overlap).

## Test set

25 questions written from passages actually present in the corpus
(`data/qa/qa_test_set.json`). Relevance rule (mechanical,
reproducible): a chunk is relevant to a question if it contains at
least one of the question's key phrases. The rule is conservative —
a chunk can answer a question without containing the exact phrase —
so recall is a lower bound. Mean relevant chunks per question: 1.6 at
512 tokens (mostly 1–2), which caps precision@5 at about 0.32.

## Retrieval (mean over 25 questions)

| method | chunk | k | precision | recall | MRR |
| --- | --- | --- | --- | --- | --- |
| dense (nomic-embed-text) | 256 | 3 | 0.320 | 0.579 | 0.640 |
| dense (nomic-embed-text) | 256 | 5 | 0.208 | 0.629 | 0.648 |
| dense (nomic-embed-text) | 256 | 10 | 0.140 | 0.856 | 0.676 |
| dense (nomic-embed-text) | 512 | 3 | 0.200 | 0.424 | 0.433 |
| dense (nomic-embed-text) | 512 | 5 | 0.152 | 0.528 | 0.459 |
| dense (nomic-embed-text) | 512 | 10 | 0.112 | 0.756 | 0.483 |
| dense (nomic-embed-text) | 1024 | 3 | 0.280 | 0.605 | 0.620 |
| dense (nomic-embed-text) | 1024 | 5 | 0.192 | 0.705 | 0.636 |
| dense (nomic-embed-text) | 1024 | 10 | 0.116 | 0.795 | 0.642 |
| sparse (TF-IDF) | 256 | 3 | 0.307 | 0.555 | 0.540 |
| sparse (TF-IDF) | 256 | 5 | 0.216 | 0.638 | 0.550 |
| sparse (TF-IDF) | 256 | 10 | 0.140 | 0.847 | 0.569 |
| sparse (TF-IDF) | 512 | 3 | 0.253 | 0.564 | 0.507 |
| sparse (TF-IDF) | 512 | 5 | 0.192 | 0.652 | 0.527 |
| sparse (TF-IDF) | 512 | 10 | 0.132 | 0.880 | 0.556 |
| sparse (TF-IDF) | 1024 | 3 | 0.253 | 0.510 | 0.460 |
| sparse (TF-IDF) | 1024 | 5 | 0.192 | 0.620 | 0.490 |
| sparse (TF-IDF) | 1024 | 10 | 0.136 | 0.885 | 0.522 |

Findings:

- **Best configuration: dense embeddings, 256-token chunks.**
  MRR 0.648 at k=5 and 0.676 at k=10; precision@3 0.320 is the best
  precision in the whole table.
- **Chunk size matters and is not monotonic.** For dense retrieval,
  MRR@5 is 0.648 (256) > 0.636 (1024) > 0.459 (512). The 512-token
  chunks are the worst: on slide decks they tend to straddle a slide
  boundary and mix two topics, while 256-token chunks stay inside one
  slide and 1024-token chunks cover a whole slide section.
- **Dense beats sparse at 256 and 1024 tokens, but TF-IDF wins at
  512 tokens** (MRR@5 0.527 vs 0.459). On this keyword-heavy slide
  corpus with an exact-phrase relevance rule, the classical baseline
  is genuinely competitive. Best-vs-best, dense-256 (0.648) still
  beats TF-IDF-256 (0.550).
- **More chunks help recall, hurt precision.** Recall@10 reaches
  0.856 (dense-256) and 0.885 (TF-IDF-1024), while precision falls
  mechanically because each question has only 1–2 relevant chunks.

## Generation (best config: 256 tokens, top-k = 5, Llama 3.2)

| signal | value |
| --- | --- |
| Faithful (LLM judge YES) | 8 / 25 (0.32) |
| Mean lexical support (answer words found in retrieved chunks) | 0.83 |
| Mean expected-answer overlap | 0.67 |
| Answers containing a key phrase verbatim | 11 / 25 (0.44) |

Read the judge number with care. The judge is the same small local
model (Llama 3.2 3B) that generated the answers, and it proved
unreliable: it returned NO for verbatim-correct answers — Q06
(CRISP-DM definition), Q12 (DBSCAN / mean-shift / affinity
propagation), Q13 (ranking module), Q16, Q19 and Q20 all have
expected-answer overlap 1.00 and were still judged NO. The judge rate
(0.32) therefore understates faithfulness. The deterministic signals
are more trustworthy: on average 83% of an answer's content words
appear in the retrieved chunks, and the answer contains two thirds
of the expected answer's content words.

Real failure modes (from the per-question file):

- **Elaboration beyond the context (Q07, k-means).** The answer
  correctly starts with grouping points into k clusters, then adds
  E-step / M-step (expectation–maximisation) machinery that belongs
  to EM, not k-means, and is not in the context. Judge: NO, correctly.
- **Answering a nearby question (Q09, Apriori principle).** The
  answer describes generating frequent itemsets and association rules
  instead of the principle (eliminating candidate itemsets without
  counting support). Judge: NO, defensibly.
- **Wrong passage (Q22, silhouette analysis).** The model answered
  "Measuring Cluster Validity Via Correlation" instead of silhouette
  analysis. Judge: NO, correctly.

## Embedding clusters (KMeans k = 6 on the 512-token embeddings)

| cluster | size | top terms | what it is |
| --- | --- | --- | --- |
| 2 | 200 | engineering, data, state, university, jose, san, chandrasekar, vuppalapati, professor, cmpe | slide headers / title blocks |
| 0 | 129 | data, enterprise, software, service, application, business, process, management, integration, project | CMPE-272 enterprise software |
| 4 | 119 | network, data, access, service, file, routing, use, protocol, snmp | networking / SNMP (CMPE-272) |
| 1 | 98 | agent, azure, agents, data, foundry, service, model, microsoft, tools, openai | AI agents on Azure (CMPE-256) |
| 5 | 83 | andrew, bond, right, like, know, things, want, gonna, just, going | spoken lecture transcripts |
| 3 | 59 | cisco, public, reserved, rights, affiliates, webex, meeting, video, edge, expressway | Cisco/Webex hackathon material |

PCA to 2-D explains only 15.2% of the variance (PC1 8.7%, PC2 6.5%),
as expected for 768-d embeddings — the plot shows separation, not the
full structure.

## Cost

- Index builds: 512 tokens 1247 s, 256 + 1024 tokens about 42 min
  combined (CPU-only Ollama embeddings, ~2 s per chunk).
- Full evaluation run: 4318 s (~72 min), dominated by the 50 local
  LLM calls (25 answers + 25 judge calls) under CPU contention and
  model reloads.
