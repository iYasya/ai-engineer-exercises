# classical-ml, level 3 — Churn scoring model

The level 3 project of the `classical-ml` skill in the tracker.

## Project

A churn scoring model on tabular data with several rows per customer and a period column: the scaffold's seeded generator `make_churn_frame` at 5,000 customers × 12 monthly periods, plus optionally a public churn or credit-risk table with a customer id and a date (record the choice in the README): (1) preprocessing (numeric, categorical, `TargetEncoder` for high cardinality) and `HistGradientBoostingClassifier` with early stopping are one sklearn `Pipeline` saved as one joblib file; (2) the README names the CV strategy (`GroupKFold` by customer on periods 1-9) and gives a table scheme (KFold, GroupKFold, held-out periods 10-12) | ROC AUC with a sentence on why KFold is optimistic; (3) a paired bootstrap (1,000 resamples of the held-out period) gives the ROC AUC of the model and of logistic regression with 95% intervals and the interval of their difference; (4) probabilities are calibrated on a later period not used for training, the README shows the Brier score before and after and the calibration plot, and a top-10 permutation-importance table on held-out rows (the ID-like `account_number` near zero).

**Stack:** scikit-learn, pandas, numpy, joblib, matplotlib. Gradient boosting is
`HistGradientBoostingClassifier`; XGBoost or LightGBM are optional extras you may add yourself.
No LLM and no network in tests.

## Dataset

The main input is `churn_scoring.synthetic.make_churn_frame(n_customers=5000, n_periods=12)`, a
seeded generator with the traps the project is about: several rows per customer, a `period`
column, a high-cardinality `zip_code` and an ID-like `account_number` with no signal. Development
data is periods 1-9, the held-out periods are 10-12. Optionally also use a public churn or
credit-risk table that has a customer id and a date or period column (a table with one row per
customer, like the IBM Telco sample, has no held-out period and does not work). Put it under
`data/` (gitignored), describe its roles in a `ColumnSpec`, and record the choice in your README;
the `live` test runs the pipeline on it.

## Scaffold

- `src/churn_scoring/models.py` — `RANDOM_STATE`, `LeakageError`, `ColumnSpec` (column roles) and
  the result dataclasses (`PeriodSplit`, `CvResult`, `ValidationRow`, `MetricInterval`, `ModelComparison`,
  `CalibrationReport`, `ImportanceReport`).
- `src/churn_scoring/synthetic.py` — working seeded data generator (test infrastructure).
- `src/churn_scoring/data.py` — `load_dataset`.
- `src/churn_scoring/features.py` — `build_preprocessor` (`ColumnTransformer`).
- `src/churn_scoring/modeling.py` — `build_model_pipeline`, `build_baseline_pipeline`,
  `save_artifact`, `load_artifact`.
- `src/churn_scoring/validation.py` — `split_by_period`, `group_folds`, `naive_folds`,
  `cross_validate`, `validation_table` (KFold | GroupKFold | held-out periods).
- `src/churn_scoring/comparison.py` — `bootstrap_interval`, `compare_models` (paired bootstrap, 1,000 resamples at 95%).
- `src/churn_scoring/calibration.py` — `calibrate`, `calibration_report`, `plot_calibration`,
  `temporal_calibration_split`.
- `src/churn_scoring/interpretation.py` — `permutation_report` (top-10 table).
- `tests/conftest.py` — working fixtures: `spec`, `churn_df`, `tiny_churn_df` (small frames from the generator; the 5,000 × 12 default is for your own runs).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. One test is marked
  `live` (a real dataset in `data/`) and is deselected by default (`uv run pytest -m live`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold (deliverables you write), in this README: the CV-strategy justification and
the scheme | ROC AUC table with the KFold sentence, the model-vs-logistic-regression intervals, the
Brier score before and after with the calibration plot, and the top-10 permutation table.

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
