# experiment-tracking, level 3 — Experiment platform

The level 3 project of the `experiment-tracking` skill in the tracker.

## Project

An experiment platform for a team project: (1) every run logs parameters, metrics, the git commit,
the data version (DVC) and the environment; (2) any registered model version can be retrained from
the logged information with metrics within tolerance; (3) a hyperparameter search of 30+ trials,
compared in the MLflow UI with a chart in the README; (4) serving loads the model only by alias,
and switching the alias changes the model without a code deploy.

**Stack:** MLflow (tracking, Model Registry, `MlflowClient`), Optuna with `MedianPruner`, DVC for
data versions, scikit-learn. No LLM. Weights & Biases is not part of this project.

## Scaffold

- `src/experiment_platform/models.py` — `TrainConfig`, `DataRef`, `GitState`, `ReproductionReport`,
  `PromotionDecision`, `SearchResult` and the tag-name constants.
- `src/experiment_platform/data.py` — seeded synthetic dataset and CSV read/write (test
  infrastructure, already working).
- `src/experiment_platform/environment.py` — git state, DVC data version, environment info.
- `src/experiment_platform/training.py` — `train`, the deterministic model every run tracks.
- `src/experiment_platform/tracking.py` — `run_tracked` (criterion 1).
- `src/experiment_platform/reproduce.py` — `DataResolver` protocol, `reproduce_version` (criterion 2).
- `src/experiment_platform/search.py` — `run_search`, `best_trial_config` (criterion 3).
- `src/experiment_platform/registry.py` — `register_run_model`, `promote_if_better`.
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
