# ml-pipelines, level 3 — Retraining pipeline

The level 3 project of the `ml-pipelines` skill in the tracker.

## Project

An end-to-end retraining pipeline: (1) one command or a scheduled run executes
ingest → validate → train → evaluate → register, and every step is idempotent and can be rerun on
its own; (2) the model is registered only after passing a gate against the champion, otherwise the
pipeline ends with an explicit report; (3) a batch scoring job in Docker writes predictions with
the model version to PostgreSQL; (4) a test confirms that training and serving preprocessing
produce identical features.

**Stack:** DVC or Prefect, scikit-learn, FastAPI, PostgreSQL, Docker, pydantic.

## Scaffold

- `src/retrain_pipeline/models.py` — dataclasses (`DateRange`, `FeatureParams`, `EvalReport`, `GateReport`, `StepResult`, `PipelineRun`, `Prediction`) and the `Model` protocol (carries its `feature_params`).
- `src/retrain_pipeline/protocols.py` — ports: `DataSource`, `ModelRegistry`, `StepStore`, `PredictionStore`.
- `src/retrain_pipeline/config.py`, `errors.py` — `PipelineConfig`, `GateConfig` (the drop threshold has no default), error types.
- `src/retrain_pipeline/features.py` — the single preprocessing used by training, batch and API: `fit_feature_params` (train rows only), `build_features`, `build_matrix`.
- `src/retrain_pipeline/steps.py` — `ingest`, `validate`, `train`, `evaluate`, `content_hash`.
- `src/retrain_pipeline/gate.py` — `evaluate_gate`, `render_report`.
- `src/retrain_pipeline/pipeline.py` — `run_pipeline` (injected `train_fn`, step caching, `only=`), and `main`, the one-command CLI.
- `src/retrain_pipeline/adapters.py` — real adapter stubs: `CsvDataSource`, `FileStepStore`, `FileModelRegistry`, `PostgresPredictionStore`.
- `src/retrain_pipeline/scoring.py` — `batch_score` and the container `main`.
- `src/retrain_pipeline/serving.py` — `create_app` (FastAPI, lazy import).
- `src/retrain_pipeline/flow.py` — Prefect flow stub (lazy import, `orchestration` extra).
- `dvc.yaml`, `Dockerfile`, `docker-compose.yml`, `sql/predictions.sql` — skeletons with TODOs.
- `tests/conftest.py` — working fakes: `ScriptedModel`, `scripted_train` (a `train_fn` with no
  `ml` extra), `FakeSource` (fails N times), `InMemoryRegistry`, `InMemoryStepStore` (keeps step
  outputs for `only=`), `InMemoryPredictionStore` (keyed by `(entity_id, score_date)`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

**Optional extras.** Heavy libraries are not installed by `uv sync`: `uv sync --extra ml` (scikit-learn,
pandas), `--extra orchestration` (Prefect), `--extra db` (psycopg), `--extra serving` (FastAPI at
runtime). `uv.lock` resolves all extras.
The default pytest run deselects `integration` (Docker, PostgreSQL) and `heavy` (needs extras) tests:
run them with `uv run pytest -m integration` or `-m heavy`. A scheduled run needs a Prefect deployment
(`retrain_flow.serve(cron=...)`), which is outside the checks.

Deliverables outside the scaffold: a short note on the chosen gate threshold and why.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
