# requirements-scoping, level 3 — Pre-sales package and POC demo for email order intake

The level 3 project of the `requirements-scoping` skill in the tracker.

## Project

A full pre-sales package for the fictional logistics company from Tasks 1–6, which wants to automate order intake from email: (1) discovery notes with a stakeholder map (5 groups) and the as-is process with monthly volumes, handling time and error rate as the baseline; (2) a prioritisation matrix of 5+ use cases with value in EUR/year and feasibility scores, and a one-paragraph justification of the choice; (3) a POC SOW with in/out of scope, customer dependencies with dates and numeric acceptance criteria (for example, line F1 ≥ 0.9) on a test set of 50+ labelled order emails that you write as the set agreed with the customer; (4) PERT range estimates (E ± 2σ) for the POC and for production with a RAID log of 8+ entries with owners, plus a working POC demo that runs that test set and prints each acceptance metric (PO number accuracy, delivery date accuracy, line F1, order exact match) with pass/fail and the overall verdict. (Paid API, < $1.)

**Stack:** Python, `anthropic` SDK, pydantic, JSON Lines test set. The extractor model is
`claude-haiku-5-5` (a bulk role over 50+ emails, set in `config.py`); cost as in the note above.

## Scaffold

Only the code parts are scaffolded. The discovery notes, stakeholder map, as-is process, SOW and
the justification of the choice are documents and are deliverables outside the scaffold, as is the
acceptance-criteria table of the SOW (it feeds `demo.py`).

- `src/poc_scoping/config.py` — extractor model id and call settings (Haiku 5.5).
- `src/poc_scoping/models.py` — `UseCase`, `RaidItem`, `ThreePointEstimate`, `EstimateRange`, `Order`,
  `LabeledEmail`, `AcceptanceCriterion`, `AcceptanceReport`.
- `src/poc_scoping/prioritisation.py` — `rank_use_cases` (weighted scoring with explicit weights)
  and `place_on_matrix` (2x2 value / feasibility quadrants).
- `src/poc_scoping/estimation.py` — PERT three-point estimates and aggregation into a range.
- `src/poc_scoping/raid.py` — `RaidLog` and `load_raid_log` for your `data/raid_log.json` (8+ entries
  with owners).
- `src/poc_scoping/testset.py` — `load_test_set` for the agreed test set (JSON Lines, 50+ emails).
- `src/poc_scoping/extractor.py` — the `OrderExtractor` protocol and `ClaudeOrderExtractor`, already
  implemented (a `messages.parse` call with refusal and `max_tokens` handling), because extraction
  is not what this skill teaches.
- `src/poc_scoping/metrics.py` — acceptance metrics, criteria checks, `build_report`.
- `src/poc_scoping/demo.py` — `run_poc`, `format_report`, the CLI (`main`, with a `__main__` guard):
  `uv run python -m poc_scoping.demo --test-set data/test_set.jsonl --criteria data/criteria.json`
  (needs `ANTHROPIC_API_KEY`; exit code 0 when accepted, 1 when not).
- `data/sample_test_set.jsonl` — two sample emails to show the format. Yours to write: `data/test_set.jsonl`
  (the 50+ labelled emails you declare as agreed with the customer) and `data/raid_log.json`.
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
