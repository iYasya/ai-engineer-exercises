# ai-product-discovery, level 3 — Discovery dossier

The level 3 project of the `ai-product-discovery` skill in the tracker.

## Project

A discovery dossier for a real AI feature (for example, auto-categorising expenses or drafting support
replies): (1) a comparison with a non-AI baseline (rules or search) on the same 100+ labelled examples;
(2) spike results on two or more models with a failure taxonomy; (3) success and kill criteria with
numbers for quality, latency and cost per task, fixed before building; (4) a go/no-go decision with an
interaction pattern (augmentation or automation) justified by the error-cost analysis.

**Stack:** `anthropic` Messages API (default model `claude-opus-5-5`), pydantic. The scaffold uses
expense categorisation as the example domain; replace it with your own feature.

## Scaffold

The dossier itself (the write-up, the go/no-go decision, the real labelled set) is a document and is
outside the scaffold. Only the measuring code is here.

- `src/discovery_dossier/models.py` — `LabelledExample`, `Prediction`, `Pricing` (no defaults: fill in
  your model's prices), `RunResult`.
- `src/discovery_dossier/dataset.py` — `load_examples`, `validate_dataset` (stubs); `seed_examples`
  (six examples, working, for tests).
- `src/discovery_dossier/systems.py` — `Categoriser` protocol, `RulesBaseline`, `ModelCategoriser`,
  `run_system` (stubs); `ScriptedCategoriser` (working fake, test infrastructure).
- `src/discovery_dossier/metrics.py` — pass rate, per-label precision/recall, p95 latency, cost per
  task, paired baseline-vs-model differences (stubs).
- `src/discovery_dossier/taxonomy.py` — `FailureKind`, `classify_failure`, `failure_taxonomy` (stubs).
- `src/discovery_dossier/criteria.py` — `SuccessCriteria`, `KillCriteria`, `evaluate_criteria`,
  `ErrorCosts`, `choose_pattern` (stubs).
- `tests/conftest.py` — `examples`, `perfect_model`, `flawed_model` fixtures (working).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.
Tests never call a model by default. The one `live` test (`tests/test_systems.py`) is the real-API
spike run on two models; it is deselected by default (`-m 'not live'` in `addopts`); run it with
`uv run pytest -m live` (needs `ANTHROPIC_API_KEY` or `ant auth login`).

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
