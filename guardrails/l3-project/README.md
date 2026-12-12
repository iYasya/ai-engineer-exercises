# guardrails, level 3 — Guardrail layer middleware

The level 3 project of the `guardrails` skill in the tracker.

## Project

A guardrail layer as middleware for an LLM service: (1) the set of input and output rails is
configured per route, and every decision is logged with the rail name, score, verdict and latency;
(2) on a labelled set of 200+ examples (harmful, ordinary, borderline) a report shows precision,
recall and false positive rate for each rail; (3) input rails add no more than 150 ms to p95
latency thanks to parallel execution, confirmed by measurement; (4) each rail is set to fail-open
or fail-closed on a classifier timeout, and both behaviours are covered by tests.

**Stack:** `anthropic` SDK (LLM classifier rail, default model `claude-opus-5-5`), pydantic, `asyncio`.

## Scaffold

- `src/guardrail_layer/models.py` — `Direction`, `Verdict`, `FailMode`, `RailScore`, `Decision`,
  `GuardedResponse`, `LabelledExample`.
- `src/guardrail_layer/rails.py` — the `Rail` protocol and `LlmClassifierRail` (stub).
- `src/guardrail_layer/config.py` — `RailConfig` (threshold, timeout, explicit fail mode),
  `RouteConfig`, `LayerConfig`, `load_config`.
- `src/guardrail_layer/decision_log.py` — the `DecisionLog` protocol and `LoggingDecisionLog`.
- `src/guardrail_layer/middleware.py` — `run_rail` and `GuardrailMiddleware.handle`.
- `src/guardrail_layer/evaluation.py` — `confusion_metrics`, `load_examples`, `evaluate_rail`,
  `render_report`.
- `src/guardrail_layer/latency.py` — `percentile` and `measure_added_latency`.
- `data/` — put `labelled.jsonl` (200+ rows) here; you write and label it.
- `tests/conftest.py` — working fakes: `FakeRail` (scripted scores, delay, hang, error),
  `FakeGenerate` (cancellable, counts completions and cancellations), `RecordingLog`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
  Tests marked `live` call a real LLM and are deselected by default (`uv run pytest -m live`).

Deliverable outside the scaffold: the written measurement of the 150 ms p95 result.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
