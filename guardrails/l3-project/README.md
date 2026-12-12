# guardrails, level 3 — Guardrail layer middleware

The level 3 project of the `guardrails` skill in the tracker.

## Project

A guardrail layer as middleware in front of the llm-apis chat service (or any FastAPI LLM endpoint): (1) the set of input and output rails, with at least two different classifiers (for example, `omni-moderation-latest`, Llama Guard 3 via Ollama, an LLM classifier), is configured per route, and every decision is logged with the rail name, score, verdict and latency; (2) on a labelled set of 200+ examples (harmful, ordinary, borderline: Task 2's 100 responses, Task 6's 40 requests and your own) a table shows precision, recall and false positive rate per rail; (3) input rails run in parallel with generation and add no more than 150 ms to p95 latency over 100 requests compared with the same requests without rails; (4) each rail is set to fail-open or fail-closed on a classifier timeout, and both behaviours are covered by tests. (Paid API, ~$1.)

**Stack:** `anthropic` SDK, `httpx2` (OpenAI moderation and Ollama calls), pydantic, `asyncio`. Model ids
live in `src/guardrail_layer/settings.py`: the LLM classifier rail defaults to `claude-haiku-5-5`
(a bulk, latency-bound role; `effort: low`, thinking disabled), `omni-moderation-latest` and
`llama-guard3` for the other two. For the `live` tests only: copy `.env.example` to `.env`, fill in the keys and export them
(`set -a; source .env; set +a`; nothing in the package reads `.env`).

## Scaffold

- `src/guardrail_layer/models.py` — `Direction`, `Verdict`, `FailMode`, `RailScore`, `Decision`,
  `GuardedResponse`, `LabelledExample`.
- `src/guardrail_layer/rails.py` — the `Rail` protocol and three stubs: `LlmClassifierRail`,
  `ModerationRail` (OpenAI moderation), `LlamaGuardRail` (Ollama).
- `src/guardrail_layer/settings.py` — classifier model ids and endpoints (working).
- `src/guardrail_layer/config.py` — `RailConfig` (threshold, timeout, explicit fail mode),
  `RouteConfig`, `LayerConfig`, `load_config`.
- `src/guardrail_layer/decision_log.py` — the `DecisionLog` protocol and `LoggingDecisionLog`.
- `src/guardrail_layer/middleware.py` — `run_rail` and `GuardrailMiddleware.handle`.
- `src/guardrail_layer/evaluation.py` — `confusion_metrics`, `load_examples`, `evaluate_rail`,
  `render_report`.
- `src/guardrail_layer/latency.py` — `percentile` and `measure_added_latency`.
- `data/` — put `labelled.jsonl` (200+ rows) here: Task 2's 100 responses, Task 6's 40 requests and your
  own, labelled by you.
- `tests/conftest.py` — working fakes: `FakeRail` (scripted scores, delay, hang, error),
  `FakeGenerate` (cancellable, counts completions and cancellations), `RecordingLog`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
  Tests marked `live` call a real LLM and are deselected by default (`uv run pytest -m live`).

Deliverable outside the scaffold: the table of the 100-request p95 measurement (baseline, guarded,
added) and the per-rail precision / recall / FPR table in your README.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass, and the acceptance measurement of criterion 3
(`live`, needs the API key and a local Ollama) passes too.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
uv run pytest -m live -k added_p95
```
