# ai-product-metrics, level 3 — Metrics layer for a deployed AI feature

The level 3 project of the `ai-product-metrics` skill in the tracker.

## Project

A metrics layer for a deployed AI feature: (1) the product event schema is implemented in the
frontend and backend and joins to traces by trace id; (2) SQL models for the adoption funnel, 4-week
cohort retention, acceptance and edit share; (3) a dashboard with an outcome metric, drivers and at
least 3 guardrails with thresholds; (4) a written review of one release using the dashboard,
including a case where a proxy metric (for example, acceptance) moved opposite to the outcome.

**Stack:** Python, pydantic, SQL (SQLite, in memory, in the tests).

## Scaffold

- `src/ai_metrics/models.py` — the five product event classes (discriminated by `name`),
  `MetricDefinition`, `SegmentRate`.
- `src/ai_metrics/events.py` — `EventSink` protocol, `InMemorySink` (works), `EventEmitter` and
  `parse_event` stubs.
- `src/ai_metrics/warehouse.py` — SQLite schema (`traces`, `product_events`, `eligible_users`,
  `complaints`) and `connect()` (work); `SqliteEventSink` (the backend sink into
  `product_events`), `run_sql_model` and `seed_demo_data` stubs.
- `src/ai_metrics/sql/*.sql` — empty SQL model files (funnel, cohort retention, acceptance, edit
  share, trace-join check) with the expected output in comments.
- `src/ai_metrics/edit_share.py`, `acceptance.py` — normalised edit distance, edit share, acceptance.
- `src/ai_metrics/holdout.py` — naive vs holdout comparison.
- `src/ai_metrics/scorecard.py` — thresholds, breaches, `Alerter` protocol, `RecordingAlerter` (works),
  `build_scorecard`.
- `tests/conftest.py` — in-memory warehouse, `InMemorySink`, an `EventEmitter` with a fixed clock.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Deliverables outside the scaffold: the frontend emitter (TypeScript, posting JSON that
`parse_event` validates), the dashboard itself (Metabase, Grafana, a notebook...), the metric tree
document, and the written release review (part 4).

Tests never use the network, a database server or an LLM.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
