# Retrieval evaluation (mean over 25 QA questions)

Relevance: a chunk counts as relevant if it contains at least one of the question's key phrases (see data/qa/qa_test_set.json).

| method | chunk_tokens | top_k | precision | recall | rr |
| --- | --- | --- | --- | --- | --- |
| dense (nomic-embed-text) | 256 | 3 | 0.32 | 0.579 | 0.64 |
| dense (nomic-embed-text) | 256 | 5 | 0.208 | 0.629 | 0.648 |
| dense (nomic-embed-text) | 256 | 10 | 0.14 | 0.856 | 0.676 |
| dense (nomic-embed-text) | 512 | 3 | 0.2 | 0.424 | 0.433 |
| dense (nomic-embed-text) | 512 | 5 | 0.152 | 0.528 | 0.459 |
| dense (nomic-embed-text) | 512 | 10 | 0.112 | 0.756 | 0.483 |
| dense (nomic-embed-text) | 1024 | 3 | 0.28 | 0.605 | 0.62 |
| dense (nomic-embed-text) | 1024 | 5 | 0.192 | 0.705 | 0.636 |
| dense (nomic-embed-text) | 1024 | 10 | 0.116 | 0.795 | 0.642 |
| sparse (TF-IDF) | 256 | 3 | 0.307 | 0.555 | 0.54 |
| sparse (TF-IDF) | 256 | 5 | 0.216 | 0.638 | 0.55 |
| sparse (TF-IDF) | 256 | 10 | 0.14 | 0.847 | 0.569 |
| sparse (TF-IDF) | 512 | 3 | 0.253 | 0.564 | 0.507 |
| sparse (TF-IDF) | 512 | 5 | 0.192 | 0.652 | 0.527 |
| sparse (TF-IDF) | 512 | 10 | 0.132 | 0.88 | 0.556 |
| sparse (TF-IDF) | 1024 | 3 | 0.253 | 0.51 | 0.46 |
| sparse (TF-IDF) | 1024 | 5 | 0.192 | 0.62 | 0.49 |
| sparse (TF-IDF) | 1024 | 10 | 0.136 | 0.885 | 0.522 |

