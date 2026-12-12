# model-monitoring, level 3 — Model monitoring service

The level 3 project of the `model-monitoring` skill in the tracker.

## Project

A monitoring service for the pipeline's model: (1) every prediction is logged with the model version and features, and labels are joined as they arrive; (2) a daily job computes drift for the top features, data quality checks and metrics on the labelled part and stores everything in PostgreSQL; (3) a dashboard or report shows trends per model version; (4) a simulated drift scenario triggers an alert and retraining, documented in the README.

**Stack:** PostgreSQL via psycopg 3, pandas/numpy/scipy (PSI, `ks_2samp`), Pandera, pydantic. No LLM calls. The model is a synthetic churn-like classifier, so the project is standalone.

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
- `src/model_monitor/simulate.py` — `make_frame` (working seeded generator with data and concept drift) and `run_drift_scenario` stub.
- `sql/schema.sql`, `sql/weekly_metrics.sql` — SQL skeletons; `docker-compose.yml` — PostgreSQL skeleton (not started by the scaffold).
- `ci/daily-monitoring.yml` — scheduled workflow skeleton. GitHub only runs workflows from the repository root, so copy it to `.github/workflows/` and keep `working-directory`.
- `tests/conftest.py` — fixed clock, seeded reference frame, specs, store and recording fakes.
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

The README write-up of the simulated scenario (step 4) is a deliverable outside the scaffold. Tests marked `integration` need PostgreSQL and are deselected by default: `docker compose up -d && uv run pytest -m integration`.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
