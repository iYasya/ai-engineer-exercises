# classical-ml, level 3 — Churn scoring model

The level 3 project of the `classical-ml` skill in the tracker.

## Project

A scoring model (churn or credit risk) on tabular data: (1) preprocessing and model are one
sklearn `Pipeline` saved as one artifact; (2) the CV strategy (groups or time) is justified in the
README, and the score on a held-out period is reported next to CV; (3) the model is compared with
logistic regression with a bootstrap interval for the metric; (4) probabilities are calibrated
(Brier score and calibration plot), and the top features are explained with permutation importance.

**Stack:** scikit-learn, pandas, numpy, joblib, matplotlib. Gradient boosting is
`HistGradientBoostingClassifier`; XGBoost or LightGBM are optional extras you may add yourself.
No LLM and no network in tests.

## Dataset

Your choice of a public churn or credit-risk table with a customer identifier and a time column
(for example the IBM Telco churn sample, or any dataset you can split by period); record the
choice in your README. Put it under `data/` (gitignored) and describe its roles in a `ColumnSpec`.
Until then, `churn_scoring.synthetic.make_churn_frame` generates a seeded stand-in with the
same traps: several rows per customer, a `period` column, a high-cardinality `zip_code` and an
ID-like `account_number` with no signal.

## Scaffold

- `src/churn_scoring/models.py` — `RANDOM_STATE`, `LeakageError`, `ColumnSpec` (column roles) and
  the result dataclasses (`PeriodSplit`, `CvResult`, `MetricInterval`, `ModelComparison`,
  `CalibrationReport`, `ImportanceReport`).
- `src/churn_scoring/synthetic.py` — working seeded data generator (test infrastructure).
- `src/churn_scoring/data.py` — `load_dataset`.
- `src/churn_scoring/features.py` — `build_preprocessor` (`ColumnTransformer`).
- `src/churn_scoring/modeling.py` — `build_model_pipeline`, `build_baseline_pipeline`,
  `save_artifact`, `load_artifact`.
- `src/churn_scoring/validation.py` — `split_by_period`, `group_folds`, `naive_folds`,
  `cross_validate`.
- `src/churn_scoring/comparison.py` — `bootstrap_interval`, `compare_models` (paired bootstrap).
- `src/churn_scoring/calibration.py` — `calibrate`, `calibration_report`, `plot_calibration`,
  `temporal_calibration_split`.
- `src/churn_scoring/interpretation.py` — `permutation_report`, `compare_with_builtin_importance`.
- `tests/conftest.py` — working fixtures: `spec`, `churn_df`, `tiny_churn_df` (from the generator).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. One test is marked
  `live` (a real dataset in `data/`) and is deselected by default (`uv run pytest -m live`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold (deliverables you write): the CV-strategy justification and the
interpretation of the calibration plot and top features, in this README.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
