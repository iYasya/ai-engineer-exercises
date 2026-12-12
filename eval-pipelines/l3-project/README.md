# eval-pipelines, level 3 — RAG evaluation pipeline

The level 3 project of the `eval-pipelines` skill in the tracker.

## Project

A RAG Evaluation Pipeline for the RAG pipeline from retrieval-quality over the FastAPI docs: (1) a versioned dataset of the 100 questions from eval-design Task 7 with expected answers, relevant sources and 15+ negative questions whose answer is not in the documents; (2) every run measures Retrieval Recall@5, context precision, faithfulness, answer relevance, the rate of correct refusals, cost per query and latency, and results are stored with the git sha and the dataset, prompt, model and judge versions; (3) evaluation runs automatically in CI: a smoke set on PRs that change prompts, retrieval or data, and the full set nightly, with a model response cache; (4) a report compares two RAG versions (for example dense and hybrid retrieval from Task 9) with metric deltas and a list of cases that broke, and a gate fails the PR when a retrieval strategy change worsens the metrics beyond the noise margin; (5) the trace of every case is stored, and an error analysis of failed cases classifies the causes (retrieval, chunking, generation, refusal). (Paid API, ~$2–5.)

**Stack:** plain Python runner (Inspect, Ragas or DeepEval can replace the scorers), `anthropic` for
the judge (`claude-haiku-5-5`, a bulk role; set in `config.py`, override with `JUDGE_MODEL`), pydantic, JSON files for runs, pytest. The RAG pipeline,
judge, model client and trace sink are Protocols in `ports.py`; point `RagPipeline` at your own
retrieval system (for example the one from `retrieval-quality`).

## Scaffold

- `src/rag_eval/config.py` — judge model id (`claude-haiku-5-5`, env override), `effort`, `max_tokens`.
- `src/rag_eval/models.py` — `EvalCase`, `Dataset`, `RagAnswer`, `CaseScores`, `RunVersions`,
  `CaseResult` (with an ERROR status for infrastructure failures), `RunRecord`, `FailureCause`.
- `src/rag_eval/ports.py` — `RagPipeline`, `ModelClient`, `Judge`, `TraceSink` Protocols.
- `src/rag_eval/fakes.py` — `ScriptedRag`, `FakeJudge`, `CountingModelClient`, `InMemoryTraceSink`
  (test infrastructure, already working; deterministic, no network).
- `src/rag_eval/dataset.py` — `dataset_version`, `load_dataset`, `validate_dataset` (100 cases, 15+ negatives by default).
- `src/rag_eval/smoke.py` — `select_smoke`.
- `src/rag_eval/metrics.py` — recall@k, context precision, refusal rate, percentile, bootstrap interval.
- `src/rag_eval/scorers.py` — `score_case`, `case_passed`.
- `src/rag_eval/cache.py` — `cache_key`, `CachedModelClient`.
- `src/rag_eval/runner.py` — `run_eval` and the CLI that CI runs (smoke or full set).
- `src/rag_eval/store.py` — `save_run`, `load_run`, `git_sha`, `FileTraceSink` (traces on disk).
- `src/rag_eval/compare.py` — `compare_runs`, `render_markdown`.
- `src/rag_eval/gate.py` — `evaluate_gate` and the CLI used by CI.
- `src/rag_eval/error_analysis.py` — `classify_failure`, `summarize_failures`.
- `src/rag_eval/llm_judge.py` — `LlmJudge` and the Anthropic adapter (live only).
- `ci/rag-eval.yml` — skeleton workflow. GitHub only runs workflows from the repository root, so it
  would be wired by copying it to `.github/workflows/rag-eval.yml` (the `working-directory` and
  `paths` filters already point at `eval-pipelines/l3-project`).
- `data/README.md` — what to put in the versioned FastAPI docs corpus, the eval-design Task 7 100-case dataset, baseline and gate config.
- `tests/conftest.py` — working fixtures: a 10-case dataset (8 answerable, 2 negative), `good_answer`,
  run versions, `FakeJudge`, trace sink, runs directory.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Tests marked `live` (real Anthropic API, needs `ANTHROPIC_API_KEY`) are deselected by default
(`addopts`); run them with `uv run pytest -m live`.

Deliverables outside the scaffold: the 100-question dataset and corpus, the comparison report of the
two RAG versions, and the written error analysis.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
