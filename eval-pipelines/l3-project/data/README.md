# data

Put the versioned evaluation data here:

- `corpus/` — the documents the RAG pipeline answers from (or a pointer to them).
- `dataset.jsonl` — 100 `EvalCase` lines: expected answer, `relevant_sources`, and negative
  questions (`answerable: false`) whose answer is not in the corpus.
- `baseline.json` — the stored `RunRecord` of `main`, which the CI gate compares against.
- `gate.json` — a `GateConfig`: floors and the noise margin.
