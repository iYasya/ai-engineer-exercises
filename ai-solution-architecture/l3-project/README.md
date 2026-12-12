# ai-solution-architecture, level 3 — Claims-assistant solution design

The level 3 project of the `ai-solution-architecture` skill in the tracker.

## Project

A solution design for an assistant for insurance claims handlers over policies and case history, with actions in the claims system (synthetic data: 20+ policy documents and 30+ claim cases that you generate): (1) a decision table of at least 3 alternative approaches (for example, RAG, a workflow, an agent; build versus buy) with 1–5 scores per criterion and a justified choice; (2) a C4 container diagram (Mermaid or Structurizr) of the reference architecture on one cloud platform with network boundaries, identities and data stores, plus 5+ ADRs in Nygard format; (3) 6+ NFRs written as measurable scenarios (p95 latency, availability, peak throughput, residency, RTO/RPO, monthly cost ceiling), each with a verification method, and a cost estimate at the expected and 3x load, including the break-even point of provisioned throughput versus pay-as-you-go; (4) a thin vertical slice of the chosen architecture deployed on that platform that meets the p95 latency NFR in a load test of 300+ requests at 2 RPS, with the measured p95 and pass/fail recorded in the README. (Paid API, ~$5; cloud account, ~$2–5, delete the resources afterwards.)

**Stack:** `anthropic` SDK (answer model `claude-opus-5-5`; synthetic data and the load test run on
`claude-haiku-5-5`, ids in `config.py`), pydantic, `asyncio`, pytest; the cloud platform and the
retrieval store are your choice, recorded in your ADRs.

**Cost and resources:** paid API ~$5 and a cloud account ~$2–5. Delete the cloud resources after the
load test.

## Scaffold

Only the code parts of the project are scaffolded.

- `src/solution_design/config.py` — model ids and call settings (Opus 5.5 answer, Haiku 5.5 bulk).
- `src/solution_design/synthetic.py` — `PolicyDocument`, `ClaimCase`, the generators (Haiku 5.5) and
  loaders for your 20+ policies and 30+ claim cases.
- `src/solution_design/nfr.py` — `Nfr`, `Metric`, `Comparison`, `NfrResult`, `evaluate_nfr`, `evaluate_all`.
- `src/solution_design/cost.py` — `PriceTable` (no default prices), `TrafficProfile`,
  `estimate_monthly_cost` (expected and 3x), `plan_provisioned`, `breakeven_tpm` (item (3) asks for the provisioned vs
  pay-as-you-go break-even).
- `src/solution_design/loadtest.py` — `LoadTestConfig` (with `rate_rps` for 2 RPS), `LoadTestResult`, `percentile`,
  `run_load_test`.
- `src/solution_design/slice.py` — the vertical slice: Protocols `PolicyRetriever`, `ClaimsSystem`,
  `LlmClient`, the real `AnthropicLlm` adapter (first-party or platform client via `ModelClient`)
  and `ClaimsAssistant.answer`.
- `tests/conftest.py` — working fakes: `FakeRetriever`, `FakeClaimsSystem`, `ScriptedLlm`, `FakeClock`.
- `tests/test_*.py` — a test plan: every test is skipped until you write it. Tests marked
  `integration` (deployed slice load test) and `live` (real model) are deselected by default via
  `addopts`; run them with `uv run pytest -m integration` or `-m live`.

Deliverables outside the scaffold (documents): the approach analysis, the C4/reference diagram,
the 5+ ADRs, the NFR list rationale, the cost write-up and the measured p95 with pass/fail in your
README. The deployment is yours and not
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
