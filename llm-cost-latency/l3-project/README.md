# llm-cost-latency, level 3 — Cost and latency of an LLM feature

The level 3 project of the `llm-cost-latency` skill in the tracker.

## Project

Cost and latency optimisation for an existing LLM feature (for example, the Document Extractor):
(1) a dashboard or report with cost per feature and p50/p95 latency; (2) routing: a small model by
default, a large one on validation failure, with quality measured on evals; (3) prompt caching and
response caching give documented savings; (4) a hard token budget per request and per user.

This project is standalone: it wraps "an extraction feature" behind the `ExtractionFeature` protocol
(see the `structured-output` level 3 Document Extractor for a real one; do not copy its code).

**Stack:** `anthropic` Messages API (`cache_control`, `count_tokens`), pydantic. Small model
`claude-haiku-5-5`, large model `claude-opus-5-5`; both ids are configuration (`ModelConfig`).

## Scaffold

- `src/cost_latency/models.py` — `TokenUsage`, `ExtractionRequest`/`ExtractionResult`, the
  `ExtractionFeature` protocol, `ModelConfig`.
- `src/cost_latency/feature.py` — `AnthropicExtractionFeature`, a thin adapter (stand-in for the real feature).
- `src/cost_latency/pricing.py` — `PriceTable`, `cost`, `cost_without_cache`.
- `src/cost_latency/usage.py` — `UsageRecorder`, `UsageRecord`, `percentile`, `build_report`, `format_report`.
- `src/cost_latency/router.py` — `ModelRouter`, small first, large on `ValidationFailed`.
- `src/cost_latency/caching.py` — `build_system_blocks`, response cache, `SavingsLedger`, `CachedExtractor`.
- `src/cost_latency/budget.py` — `TokenBudget`, `count_input_tokens`, `BudgetedExtractor`.
- `src/cost_latency/evals.py` — eval set loader, `run_routing_eval`, the `routing-eval` command.
- `eval/` — put `routing.jsonl` here.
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
