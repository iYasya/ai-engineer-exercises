# model-monitoring, level 3 — Model monitoring service

The level 3 project of the `model-monitoring` skill in the tracker.

## Project

A monitoring service for the adult model from the ml-pipelines project (or the scaffold's seeded generator), fed by a script with 10k predictions from two model versions over 8 weeks and labels for 80%: (1) every prediction is logged to PostgreSQL with request_id, model version, features (JSONB) and score, and labels arriving later are joined by request_id; (2) a daily job checks data quality with a Pandera schema (stopping on broken data), computes PSI and KS for the top-5 features against the reference and weekly precision/recall at a 0.5 threshold on labelled rows, and upserts all of it into PostgreSQL; (3) a report (Markdown or a dashboard) shows per model version a table week | PSI per top feature | precision | recall, never mixing versions in one series; (4) a simulated 5-day scenario with drift from day 3 sends exactly one alert (PSI > 0.25 on a top feature three days in a row) to a webhook and one retraining request, and a concept-drift run shows input drift missing it while the labelled metric catches it; the README holds the day-by-day table and the alerts.

**Stack:** PostgreSQL via psycopg 3, pandas/numpy/scipy (PSI, `ks_2samp`), Pandera, pydantic. No LLM calls. Two sources for the predictions: the adult model from the `ml-pipelines` project, or the scaffold's seeded generator (a synthetic churn-like classifier), so the project can run standalone.

## Scaffold

- `src/model_monitor/models.py` — records, `FeatureSpec`, `DriftMetric`, `QualityResult`, `PerformanceMetric`, `Alert`.
- `src/model_monitor/store.py` — `MonitoringStore` Protocol, `InMemoryStore` (working fake), `PostgresStore` stub.
- `src/model_monitor/prediction_log.py` — `PredictionLogger.log` / `attach_label`.
- `src/model_monitor/drift.py` — `psi_numeric`, `psi_categorical`, `ks_test`, `compute_drift`, `top_features`.
- `src/model_monitor/quality.py` — Pandera schema, `check_batch`, `require_clean`.
- `src/model_monitor/performance.py` — Python oracle for weekly precision/recall.
- `src/model_monitor/alerts.py` — `DriftRule`, `AlertService`, `WebhookSender`/`RetrainTrigger` Protocols with recording fakes (working) and real-adapter stubs `HttpWebhookSender`, `CommandRetrainTrigger`.
- `src/model_monitor/job.py` — `frame_from_predictions`, `load_job_config` (JSON), `DailyJob.run` and `main`, the entry point the scheduled workflow calls.
- `src/model_monitor/report.py` — `build_report`.
- `src/model_monitor/simulate.py` — `make_frame` (working seeded generator with data and concept drift), `seed_predictions` (working seeder: 10k predictions, two model versions, 8 weeks, 80% labelled) and the `run_drift_scenario` stub (5 days, drift from day 3).
- `sql/schema.sql`, `sql/weekly_metrics.sql` — SQL skeletons; `docker-compose.yml` — PostgreSQL skeleton (not started by the scaffold).
- `ci/daily-monitoring.yml` — scheduled workflow skeleton. GitHub only runs workflows from the repository root, so copy it to `.github/workflows/` and keep `working-directory`.
- `tests/conftest.py` — fixed clock, seeded reference frame, specs, store and recording fakes.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

The README write-up of the simulated scenario (step 4: the day-by-day table and the alerts) is a deliverable outside the scaffold. Tests marked `integration` need PostgreSQL and are deselected by default: `docker compose up -d && uv run pytest -m integration`.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
