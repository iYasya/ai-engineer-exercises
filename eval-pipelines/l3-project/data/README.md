# data

Put the versioned evaluation data here:

- `corpus/` — the FastAPI docs Markdown pages the RAG pipeline answers from (or a pointer to
  them): the same ~50-page corpus as in eval-design Task 7 and the retrieval-quality project.
- `dataset.jsonl` — 100 `EvalCase` lines taken from the eval-design Task 7 JSONL (`question`,
  `expected_answer`, `source_ids` become `relevant_sources`). 15+ of them are negative questions
  (`answerable: false`, empty `relevant_sources`) whose answer is not in the corpus.
- `baseline.json` — the stored `RunRecord` of `main` (for example dense retrieval from
  retrieval-quality Task 9), which the CI gate compares against.
- `gate.json` — a `GateConfig`: floors and the noise margin.

The tests never download or read the corpus.
