# llm-cost-latency, level 3 — Cost and latency of an LLM feature

The level 3 project of the `llm-cost-latency` skill in the tracker.

## Project

Cost and latency optimisation for the Document Extractor (the scaffold's adapter, or your
structured-output L3) on its 50 test documents: (1) a report with a table `feature | calls |
cost_usd | p50_ms | p95_ms | cached_share`; (2) routing: `claude-haiku-5-5` by default and
`claude-opus-5-5` on a validation failure, with a table `strategy | accuracy | cost_usd |
escalation_rate` for small-only, large-only and routed on an eval set of the 50 documents with
expected fields, where routed accuracy is at most 2 points below large-only; (3) prompt caching of
the static instructions and a response cache, with a table `mechanism | requests |
cost_without_cache | cost_with_cache | saving_%`; (4) a hard token budget per request and per user
per day that refuses a request before any model call. (Paid API, ~$1–3.)

This project is standalone: it wraps "an extraction feature" behind the `ExtractionFeature` protocol
(see the `structured-output` level 3 Document Extractor for a real one; do not copy its code).

**Stack:** `anthropic` Messages API (`cache_control`, `count_tokens`), pydantic. Small model
`claude-haiku-5-5`, large model `claude-opus-5-5`; both ids are configuration (`ModelConfig`).

## Scaffold

- `src/cost_latency/models.py` — `TokenUsage`, `ExtractionRequest`/`ExtractionResult`, the
  `ExtractionFeature` protocol, `ModelConfig`.
- `src/cost_latency/feature.py` — `AnthropicExtractionFeature`, a thin adapter (stand-in for the real feature).
- `src/cost_latency/pricing.py` — `PriceTable`, `cost`, `cost_without_cache`.
- `src/cost_latency/usage.py` — `UsageRecorder`, `UsageRecord`, `percentile`, `build_report`, `format_report`
  (the `feature | calls | cost_usd | p50_ms | p95_ms | cached_share` table).
- `src/cost_latency/router.py` — `ModelRouter`, small first, large on `ValidationFailed`.
- `src/cost_latency/caching.py` — `build_system_blocks`, response cache, `SavingsLedger`, `CachedExtractor`,
  `format_savings` (the `mechanism | requests | cost_without_cache | cost_with_cache | saving_%` table).
- `src/cost_latency/budget.py` — `TokenBudget`, `count_input_tokens`, `BudgetedExtractor`.
- `src/cost_latency/evals.py` — eval set loader, `run_routing_eval`, `format_routing_report` (the
  `strategy | accuracy | cost_usd | escalation_rate` table), `ROUTING_ACCURACY_TOLERANCE = 0.02`, the
  `routing-eval` command.
- `eval/routing.example.jsonl` — two sample lines showing the format (`id`, `instructions`, `document`,
  `expected`). Put your own `eval/routing.jsonl` next to it: the 50 documents of the `structured-output`
  Task 8 (L2) with their expected fields, one JSON object per line. The 50 are not shipped.
- `tests/conftest.py` — `scripted_client` (autospecced `AsyncAnthropic`, scripted replies or errors),
  `reply`, `FakeClock`, a test `PRICES` table (working test infrastructure).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Tests marked `live` call the real API and are deselected by default (`addopts = -m 'not live'`);
run them with `ANTHROPIC_API_KEY=… uv run pytest -m live`.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
