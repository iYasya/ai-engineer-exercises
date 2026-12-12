# ai-product-discovery, level 3 — Discovery dossier

The level 3 project of the `ai-product-discovery` skill in the tracker.

## Project

A discovery dossier for one AI feature, for example routing support tickets by category on the
Bitext customer-support dataset (or your own feature with its own data): (1) a table comparing a
non-AI baseline (rules or search) and the model on the same 100+ labelled examples: pass rate, per-label
precision and recall; (2) spike results on two or more models (one cheap, one strong): pass
rate, p95 latency, cost per task and a failure taxonomy table with counts; (3) success and kill
criteria with numbers for quality, latency and cost per task, fixed with a date before building; (4)
a go/no-go decision with an interaction pattern (augmentation or automation) justified by the FP/FN
error-cost table. (Paid API, < $1.)

**Stack:** `anthropic` Messages API (model ids in `config.py`: the classifier role defaults to `claude-haiku-5-5`, the strong system of the
spike is `claude-opus-5-5`), pydantic. The scaffold uses Bitext ticket categories as the example
domain; replace it with your own feature.

## Scaffold

Deliverables outside the scaffold: the dossier itself (the write-up, the go/no-go decision), the
FP/FN error-cost table, the success and kill criteria record with its date, and the real labelled
set. Only the measuring code is here.

Getting 100+ Bitext rows into JSONL (not run by the tests; needs the Hugging Face `datasets`
package, which is not a dependency): load `bitext/Bitext-customer-support-llm-chatbot-training-dataset`,
sample 100+ rows covering every `category`, and write one line per row as
`{"id": ..., "text": <instruction>, "expected": <category>}`, then read it with `load_examples`.

- `src/discovery_dossier/config.py` — `CHEAP_MODEL`, `STRONG_MODEL` (model ids, env-overridable).
- `src/discovery_dossier/models.py` — `LabelledExample`, `Prediction`, `Pricing` (no defaults: fill in
  your model's prices), `RunResult`.
- `src/discovery_dossier/dataset.py` — `load_examples`, `validate_dataset` (stubs); `seed_examples`
  (six Bitext-style tickets, working, for tests).
- `src/discovery_dossier/systems.py` — `Categoriser` protocol, `RulesBaseline` (with a `SEED_RULES` keyword map), `ModelCategoriser`,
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
