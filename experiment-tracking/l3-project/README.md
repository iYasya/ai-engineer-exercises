# experiment-tracking, level 3 — Experiment platform

The level 3 project of the `experiment-tracking` skill in the tracker.

## Project

An experiment platform for the churn model from the classical-ml project (or the scaffold's seeded dataset): (1) every run logs to MLflow all config parameters, per-stage and final metrics (accuracy, ROC AUC), and as tags the git commit and dirty flag, the data version (the md5 from the DVC `.dvc` file, or the file's sha256 without DVC) and the environment (Python and core package versions); (2) any registered model version can be retrained from its logged parameters and data version, and the reproduction report shows each metric's deviation, all within 0.001; (3) an Optuna search of 30+ trials with `MedianPruner`, each trial a nested run, with the parallel-coordinates or contour chart from the MLflow UI exported into the README and the best trial retrained from its logged parameters; (4) serving loads the model only by `models:/<name>@champion`, a promotion script moves the alias only when the candidate beats the champion by a set margin, and switching the alias changes the served model without a restart or a deploy. Everything runs locally (MLflow on SQLite or in docker compose), no paid services.

**Stack:** MLflow (tracking, Model Registry, `MlflowClient`), Optuna with `MedianPruner`, DVC for
data versions, scikit-learn. No LLM. The scaffold trains on its seeded synthetic dataset
(`data.make_dataset`); swap in the churn model from classical-ml when you build the real thing. Weights & Biases is not part of this project.

## Scaffold

- `src/experiment_platform/models.py` — `TrainConfig`, `DataRef`, `GitState`, `ReproductionReport`,
  `PromotionDecision`, `SearchResult` and the tag-name constants.
- `src/experiment_platform/data.py` — seeded synthetic dataset and CSV read/write (test
  infrastructure, already working).
- `src/experiment_platform/environment.py` — git state, DVC data version, environment info.
- `src/experiment_platform/training.py` — `train`, the deterministic model every run tracks.
- `src/experiment_platform/tracking.py` — `run_tracked` (criterion 1).
- `src/experiment_platform/reproduce.py` — `DataResolver` protocol, `reproduce_version`
  (criterion 2, default tolerance 0.001).
- `src/experiment_platform/search.py` — `run_search`, `best_trial_config` (criterion 3).
- `src/experiment_platform/registry.py` — `register_run_model`, `promote_if_better` (criterion 4: the
  promotion script that moves the `champion` alias by a margin; `main` runs it as
  `uv run python -m experiment_platform.registry MODEL_NAME VERSION --margin 0.005`).
- `src/experiment_platform/serving.py` — `model_uri`, `AliasModelServer` (criterion 4).
- `tests/conftest.py` — working fixtures: `client` (MLflow on a throwaway SQLite database, so no
  server and no network), `dataset`, `data_ref` (CSV plus a `.dvc` pointer), `resolver`
  (`InMemoryDataResolver`), `repo` (temporary git repository).
- `tests/test_*.py` — a test plan: every test is skipped until you write it.
- `deploy/docker-compose.yml` — skeleton of the MLflow server with PostgreSQL and a separate
  artifact store, used only by the `integration` tests.

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your
design needs it.

Markers, deselected by default (`addopts`): `integration` needs the compose stack running;
`dvc` needs the `dvc` CLI (`uv sync --extra dvc`) and a git repository. Run them with
`uv run pytest -m integration` or `-m dvc`. The `dvc` extra is optional because DVC is large; the
lock file includes it.

Deliverables outside the scaffold: the README chart of the search (export it from the MLflow UI)
and your DVC setup (`dvc init`, `dvc add`, a remote) in the repo you track.

Done when no test is skipped and all checks below pass.

```bash
uv lock && uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
