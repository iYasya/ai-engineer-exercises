# ai-solution-architecture, level 3 — Claims-assistant solution design

The level 3 project of the `ai-solution-architecture` skill in the tracker.

## Project

A solution design for a customer case (for example, an assistant for insurance claims handlers
over policies and case history, with actions in the claims system): (1) an analysis of at least 3
alternative approaches with a justified choice; (2) a reference architecture diagram on one cloud
platform with network boundaries, identities and data stores, plus 5+ ADRs; (3) measurable NFRs,
each with a verification method, and a cost estimate at the expected and 3x load; (4) a deployed
thin vertical slice of the chosen architecture that meets the latency NFR in a load test.

**Stack:** `anthropic` SDK (default model `claude-opus-5-5`), pydantic, `asyncio`, pytest; the
cloud platform and the retrieval store are your choice, recorded in your ADRs.

## Scaffold

Only the code parts of the project are scaffolded.

- `src/solution_design/nfr.py` — `Nfr`, `Metric`, `Comparison`, `NfrResult`, `evaluate_nfr`, `evaluate_all`.
- `src/solution_design/cost.py` — `PriceTable` (no default prices), `TrafficProfile`,
  `estimate_monthly_cost` (expected and 3x), `plan_provisioned`, `breakeven_tpm`.
- `src/solution_design/loadtest.py` — `LoadTestConfig`, `LoadTestResult`, `percentile`, `run_load_test`.
- `src/solution_design/slice.py` — the vertical slice: Protocols `PolicyRetriever`, `ClaimsSystem`,
  `LlmClient`, the real `AnthropicLlm` adapter (first-party or platform client via `ModelClient`)
  and `ClaimsAssistant.answer`.
- `tests/conftest.py` — working fakes: `FakeRetriever`, `FakeClaimsSystem`, `ScriptedLlm`, `FakeClock`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` (deployed slice load test) and `live` (real model) are deselected by default via
  `addopts`; run them with `uv run pytest -m integration` or `-m live`.

Deliverables outside the scaffold (documents): the approach analysis, the C4/reference diagram,
the 5+ ADRs, the NFR list rationale and the cost write-up. The deployment is yours and not
scaffolded: an HTTP entry point around `ClaimsAssistant`, real `PolicyRetriever`/`ClaimsSystem`
adapters for your chosen platform, IaC and a Dockerfile. The `integration` load test drives that
endpoint through `run_load_test` with an HTTP client you add.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
