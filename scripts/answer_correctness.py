"""Deterministic answer-correctness check (no LLM judge involved).

For every question in results/generation_eval.json, compare the
generated answer against the expected answer from
data/qa/qa_test_set.json:

* ``overlap`` — fraction of the expected answer's content words that
  appear in the generated answer.
* ``keyphrase_in_answer`` — whether the generated answer contains at
  least one of the question's key phrases verbatim.

Why this exists: the LLM-as-judge in the main evaluation is a small
local model (Llama 3.2 3B) and proved unreliable — it returned NO for
verbatim-correct answers (e.g. Q06, Q12, Q13, Q16, Q19, Q20, where the
overlap is 1.00). The judge rate is therefore reported alongside these
deterministic signals, not instead of them. The script updates
results/results_summary.json with the numbers.

Usage: python scripts/answer_correctness.py
"""

from __future__ import annotations

import json
import re
import statistics
import sys
from pathlib import Path

from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

ROOT = Path(__file__).resolve().parent.parent


def content_words(text: str) -> set[str]:
    return {
        w
        for w in re.findall(r"[a-z0-9]+", text.lower())
        if w not in ENGLISH_STOP_WORDS and len(w) > 2
    }


def main() -> None:
    gen = json.loads((ROOT / "results" / "generation_eval.json").read_text())
    qa = {
        q["id"]: q
        for q in json.loads(
            (ROOT / "data" / "qa" / "qa_test_set.json").read_text()
        )["questions"]
    }
    overlaps: list[float] = []
    keyphrase_hits = 0
    for entry in gen:
        q = qa[entry["question"]]
        expected = content_words(entry["expected_answer"])
        got = content_words(entry["answer"])
        overlap = len(expected & got) / len(expected) if expected else 0.0
        overlaps.append(overlap)
        if any(p.lower() in entry["answer"].lower() for p in q["key_phrases"]):
            keyphrase_hits += 1
    summary_path = ROOT / "results" / "results_summary.json"
    summary = json.loads(summary_path.read_text())
    summary["generation"]["answer_overlap_mean"] = round(
        statistics.mean(overlaps), 3
    )
    summary["generation"]["keyphrase_in_answer_count"] = keyphrase_hits
    summary["generation"]["keyphrase_in_answer_rate"] = round(
        keyphrase_hits / len(gen), 3
    )
    summary_path.write_text(json.dumps(summary, ensure_ascii=False, indent=1))
    print(f"n = {len(gen)}")
    print(f"mean expected-answer overlap: {statistics.mean(overlaps):.3f}")
    print(f"key phrase in answer: {keyphrase_hits}/{len(gen)}")


if __name__ == "__main__":
    main()
