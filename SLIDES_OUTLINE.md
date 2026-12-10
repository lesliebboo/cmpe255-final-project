# Slides Outline — SpongeBob RAG Demo Video (5–15 min)

Target length: about 10 minutes, 13 slides. One slide per ~45 seconds.
Speaker notes are indicated in italics under each slide. This is a plan
only; the .pptx is built from it afterwards. All numbers below are the
real results from results/results_summary.md.

1. **Title** — "SpongeBob RAG: Ask Your Course Materials Anything".
   Team SpongeBob — Weihao Fu, Ngan Nhu Ly. CMPE-255 Data Mining,
   Fall 2026.
   *Say: one line on the problem — course slides are hard to search.*

2. **Problem** — 35 lecture decks, ~247k words, no search. A student
   question ("What is CRISP-DM?") should get a short, cited answer
   instead of a keyword hunt through PDFs.
   *Say: why a RAG system and not plain keyword search.*

3. **Corpus (Data)** — What we ingested: CMPE-256 sessions 1–9 and
   CMPE-272 lectures/workshops; 35 documents kept, 5 skipped
   (duplicates, empty, no text layer). Word counts per course.
   *Say: the CMPE-255 folder on disk was empty, so the corpus is
   256 + 272 materials.*

4. **Architecture** — Diagram: PDFs → clean/chunk → nomic-embed-text
   → FAISS → top-k retrieve → Llama 3.2 → cited answer. Everything
   local, no paid APIs.
   *Say: walk the pipeline left to right in one breath.*

5. **Ingestion & chunking** — pdftotext extraction, cleaning,
   de-duplication (exact + near-duplicate), sentence-packed chunks,
   50-token overlap. Chunk counts: 1522 / 688 / 336 at 256 / 512 /
   1024 tokens.
   *Say: why overlap matters — facts split across a boundary.*

6. **Embeddings & vector store** — nomic-embed-text (768-d), FAISS
   IndexFlatIP = cosine similarity; TF-IDF baseline on the same
   chunks for comparison.
   *Say: dense vs sparse is the fair fight we set up.*

7. **Retrieval + generation (live example)** — Screenshot of the app
   answering "What is CRISP-DM?" with the cited passages and scores.
   *Say: the model may only use the retrieved passages.*

8. **Evaluation setup** — 25-question QA test set written from real
   passages; relevance rule (chunk counts if it contains a key
   phrase); metrics precision@k / recall@k / MRR; faithfulness judged
   by an LLM judge plus lexical support.
   *Say: the rule is conservative, so recall is a lower bound.*

9. **Results I — chunk size** — Chart: precision/recall/MRR at k=5
   for 256 / 512 / 1024 tokens. Winner: 256 tokens (MRR 0.648,
   precision 0.208, recall 0.629); 1024 tokens close second (0.636);
   512 tokens worst (0.459) — a 0.189 MRR gap to the winner.
   *Say: the pattern is not monotonic — 512-token chunks often
   straddle a slide boundary and mix two topics, while 256-token
   chunks stay inside one slide.*

10. **Results II — top-k and dense vs TF-IDF** — Charts: MRR vs
    top-k; dense vs TF-IDF at k=5. MRR rises with k for every size
    (256 tokens: 0.640 → 0.648 → 0.676; recall@10 0.856). Dense beats
    TF-IDF at 256 (0.648 vs 0.550) and 1024 (0.636 vs 0.490), but
    TF-IDF wins at 512 (0.527 vs 0.459).
    *Say: more chunks help recall, not precision — and the classical
    baseline is genuinely competitive on this keyword-heavy corpus.*

11. **Results III — answers and clusters** — Faithfulness chart
    (judge YES 8/25 = 0.32, mean lexical support 0.83, mean
    expected-answer overlap 0.67, key phrase in answer 11/25) and the
    KMeans embedding cluster plot (6 clusters: slide headers 200,
    enterprise software 129, networking/SNMP 119, AI agents on Azure
    98, lecture transcripts 83, Cisco/Webex 59).
    *Say: the judge rate understates faithfulness — it returned NO
    for verbatim-correct answers (Q06, Q12, Q13) — and the clusters
    recover the corpus structure.*

12. **Demo** — Screen recording of the Streamlit app: two questions,
    one easy, one the model cannot answer from the corpus (show the
    "I don't know" behaviour). Point at the citation scores.
    *Say: this is the part to record last, once the app is final.*

13. **CRISP-DM, limitations, what's next** — Methodology recap;
    honest limits (small test set, exact-phrase relevance, CPU-only
    models, no CMPE-255 decks in the corpus); future work (more
    sources, better chunking, hybrid retrieval). Repo link + thanks.
    *Say: end on the repo URL.*
