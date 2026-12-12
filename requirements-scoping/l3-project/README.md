# requirements-scoping, level 3 — Pre-sales package and POC demo for email order intake

The level 3 project of the `requirements-scoping` skill in the tracker.

## Project

A full pre-sales package for a fictional or real customer (for example, a logistics company that
wants to automate order intake from email): (1) discovery notes with a stakeholder map and the
as-is process with volumes and a baseline; (2) a prioritisation matrix of 5+ use cases with a
justified choice; (3) a POC SOW with in/out of scope, dependencies and numeric acceptance criteria
on a test set agreed with the customer; (4) range estimates for the POC and for production with a
RAID log, plus a working POC demo that reports the acceptance metrics on that test set.

**Stack:** Python, `anthropic` SDK (`claude-opus-5-5`), pydantic, JSON Lines test set.

## Scaffold

Only the code parts are scaffolded. The discovery notes, stakeholder map, as-is process, SOW and
the justification of the choice are documents and are deliverables outside the scaffold.

- `src/poc_scoping/models.py` — `UseCase`, `RaidItem`, `ThreePointEstimate`, `EstimateRange`, `Order`,
  `LabeledEmail`, `AcceptanceCriterion`, `AcceptanceReport`.
- `src/poc_scoping/prioritisation.py` — `rank_use_cases` (weighted scoring with explicit weights)
  and `place_on_matrix` (2x2 value / feasibility quadrants).
- `src/poc_scoping/estimation.py` — PERT three-point estimates and aggregation into a range.
- `src/poc_scoping/raid.py` — `RaidLog`.
- `src/poc_scoping/testset.py` — `load_test_set` for the agreed test set (JSON Lines).
- `src/poc_scoping/extractor.py` — the `OrderExtractor` protocol and `ClaudeOrderExtractor`.
- `src/poc_scoping/metrics.py` — acceptance metrics, criteria checks, `build_report`.
- `src/poc_scoping/demo.py` — `run_poc`, `format_report`, the CLI.
- `data/sample_test_set.jsonl` — two sample emails to show the format; the real test set is
  agreed with the customer and is yours to write.
- `tests/conftest.py` — `ScriptedExtractor` (working fake) and the `sample_test_set_path` fixture.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it. Tests never call the network. The one test that needs the real API is marked
`live` and deselected by default (`uv run pytest -m live` to run it).

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
