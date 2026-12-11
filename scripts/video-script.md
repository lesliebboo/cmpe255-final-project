# Video script — SpongeBob RAG: Ask Your Course Materials Anything
<!-- Target: ~10 minutes, 13 slides (slides/SpongeBob_RAG_Slides.pptx).
     Record with OBS (Display Capture, 1920x1080, 30fps), same setup as the
     Titanic midterm video. Speak over the slides; record the live Streamlit
     demo last, once the app is final. Do NOT re-run the evaluation on camera
     — the full run took ~72 minutes. First model load takes ~40 s, so start
     the app before you hit record. All numbers below are the real results
     from results/results_summary.md. -->

## 0:00–0:45 — What this project is (slide 1)

Hi — this is the walkthrough for our CMPE-255 final project, SpongeBob RAG,
by Weihao Fu and Ngan Nhu Ly.

Course slides are hard to search: 35 lecture decks, about 247,000 words,
and no search box. So we built a question-answering system over our own
course materials: ask a question in plain English, get a short answer
grounded in the slides, with citations to the passages it came from.

Everything runs locally — no paid APIs. And the part we spent the most
time on is not the chatbot, it is the evaluation: we measured whether
retrieval actually works, and under which settings.

## 0:45–1:30 — Problem (slide 2)

[Show slide 2.]

The problem in one example: a student asks "What is CRISP-DM?" Keyword
search across PDFs means opening deck after deck. A RAG system should
answer in one sentence, with the source passage attached, so you can check
it instead of trusting it.

That is why it is RAG and not plain keyword search: retrieval finds the
passages, and the language model is only allowed to answer from those
passages — if the context does not contain the answer, it must say so.

## 1:30–2:15 — Corpus (slide 3)

[Show slide 3.]

The corpus is 35 documents kept after cleaning, from 41 extracted text
files. One honest point up front: the CMPE-255 folder on disk was empty,
so the corpus is CMPE-256 sessions 1 to 9 plus CMPE-272 lectures,
workshops and transcripts. Five files were skipped: one scanned PDF with
no text layer, two near-empty notes, one exact duplicate and one
near-duplicate deck.

## 2:15–3:00 — Architecture (slide 4)

[Show slide 4, walk left to right.]

PDFs go through pdftotext extraction, cleaning and de-duplication, then
sentence-packed chunking with a 50-token overlap. Chunks are embedded
with nomic-embed-text — 768 dimensions, local Ollama — and stored in
FAISS, IndexFlatIP, which is cosine similarity. At query time we retrieve
the top-k chunks and Llama 3.2 answers from those passages only, with
[n] citations. A TF-IDF baseline runs on the same chunks, so the
dense-versus-sparse comparison is a fair fight.

## 3:00–3:45 — Ingestion and chunking (slide 5)

[Show slide 5.]

Three chunk sizes, same 50-token overlap: 1,522 chunks at 256 tokens,
688 at 512, 336 at 1,024. Overlap matters because a fact split across a
chunk boundary is lost without it — and, as the results will show, chunk
size is the single biggest lever in this system.

## 3:45–4:15 — Embeddings and vector store (slide 6)

[Show slide 6.]

Dense embeddings, nomic-embed-text, against a TF-IDF sparse baseline on
identical chunks. Same corpus, same chunking, same test set — the only
thing that changes is how similarity is computed.

## 4:15–5:00 — Retrieval and generation, live example (slide 7)

[Show slide 7, the app screenshot.]

Here is the app answering "What is CRISP-DM?" — the Cross-Industry
Standard Process for Data Mining — with the cited passages and their
scores underneath. The rule is in the prompt: the model may only use the
retrieved passages. If they do not contain the answer, it says "I don't
know based on the provided course materials." I will show this live at
the end.

## 5:00–5:45 — Evaluation setup (slide 8)

[Show slide 8.]

We wrote a 25-question test set from passages actually present in the
corpus, each with an expected answer and key phrases. A chunk counts as
relevant if it contains at least one key phrase — a mechanical,
reproducible rule, but conservative: a chunk can answer a question in
different words and still not count, so recall is a lower bound. Metrics
are precision at k, recall at k and MRR. For generation, faithfulness
was judged by an LLM judge plus two deterministic signals: lexical
support and expected-answer overlap.

## 5:45–6:45 — Results 1, chunk size (slide 9)

[Show slide 9, chart retrieval_by_chunk_size.png.]

The headline: dense retrieval with 256-token chunks wins — MRR 0.648 at
k equals 5, precision 0.208, recall 0.629; at k equals 10 the MRR is
0.676 and recall reaches 0.856.

And the pattern is not monotonic: 256 tokens at 0.648, then 1,024 at
0.636, then 512 worst at 0.459 — a 0.189 MRR gap to the winner. Our
explanation: 512-token chunks often straddle a slide boundary and mix
two topics, while 256-token chunks stay inside one slide and 1,024-token
chunks cover a whole slide section.

## 6:45–7:30 — Results 2, top-k and dense vs TF-IDF (slide 10)

[Show slide 10, charts mrr_vs_topk.png and dense_vs_tfidf.png.]

MRR rises with k for every chunk size, because more chunks help recall,
not precision — each question has only one or two relevant chunks, so
precision falls mechanically as k grows.

Dense beats TF-IDF at 256 tokens, 0.648 versus 0.550, and at 1,024,
0.636 versus 0.490. But TF-IDF wins at 512 tokens, 0.527 versus 0.459.
On this keyword-heavy slide corpus with an exact-phrase relevance rule,
the classical baseline is genuinely competitive. Best against best,
dense-256 at 0.648 still wins.

## 7:30–8:15 — Results 3, answers and clusters (slide 11)

[Show slide 11, charts faithfulness.png and embedding_clusters.png.]

For generation on the best configuration, the LLM judge marked only 8
of 25 answers faithful — 0.32. Read that number with care: the judge is
the same small local model that generated the answers, and it returned
NO for verbatim-correct answers — Q06, Q12, Q13, Q16, Q19 and Q20 all
have expected-answer overlap 1.00 and were still judged NO. The
deterministic signals are more trustworthy: on average 83 percent of an
answer's content words appear in the retrieved chunks, and the answer
contains two thirds of the expected answer's words.

The real failure modes are documented, not hidden: Q07 adds
expectation-maximisation machinery to k-means that is not in the
context; Q09 answers a nearby question about Apriori instead of the
Apriori principle; Q22 picks the wrong passage and answers about
cluster-validity correlation instead of silhouette analysis.

The embedding clusters recover the corpus structure: KMeans with k
equals 6 over the 512-token embeddings gives slide headers with 200
chunks, CMPE-272 enterprise software with 129, networking and SNMP with
119, AI agents on Azure with 98, spoken lecture transcripts with 83,
and Cisco Webex hackathon material with 59.

## 8:15–9:15 — Live demo (slide 12)

[Switch to the Streamlit app — record this part last, app already
running, first load already done.]

Two questions. First, one the corpus can answer: "What is CRISP-DM?"
— short cited answer, point at the source passages and their scores.
Second, one it cannot answer from the corpus: "What is the capital of
France?" — the model should say "I don't know based on the provided
course materials" instead of answering from its own training. That
refusal is the feature: the answer is grounded, or there is no answer.

## 9:15–10:00 — CRISP-DM, limitations, what's next (slide 13)

[Show slide 13, end on the repo URL.]

Methodology is CRISP-DM, mapped phase by phase in docs/CRISP-DM.md.
Honest limits: a small 25-question test set written by us, an
exact-phrase relevance rule, CPU-only small models, and no CMPE-255
decks in the corpus. Next steps: more sources, better chunking, hybrid
retrieval.

The code, the evaluation and the report are in the repo:
github.com/lesliebboo/cmpe255-final-project. Thanks.

## Recording checklist

- OBS Display Capture, 1920x1080, 30fps; slides full-screen, then the
  Streamlit app for the last section.
- Start Ollama and the app BEFORE recording; first load takes ~40 s.
- Do not re-run scripts/evaluate.py on camera (full run ~72 min).
- After uploading to YouTube, send the link to the assistant — it goes
  into the README, and the repo link is what gets submitted to Canvas
  by Sunday Dec 13, 23:59.
