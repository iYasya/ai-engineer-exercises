# ml-basics, level 3 — Review text classifier

The level 3 project of the `ml-basics` skill in the tracker.

## Project

A review text classifier: the dataset is cleaned and split into train/test with stratification; a
simple classification model in a scikit-learn pipeline with hyperparameters tuned by
cross-validation on train only; precision, recall, F1 and the confusion matrix on a held-out test
set compared with a `DummyClassifier` baseline; and an analysis of at least 20 model errors with
conclusions in the README.

**Stack:** scikit-learn, pandas. No LLM and no network in tests.

## Dataset

Suggested: the Stanford Large Movie Review Dataset (IMDB, `aclImdb_v1.tar.gz` from
https://ai.stanford.edu/~amaas/data/sentiment/, no login). It is balanced, so to see the
"accuracy is misleading" effect either subsample one class to about 20-30% when you build the CSV,
or pick an imbalanced review dataset instead (your call; record the choice in your README).

`uv run python scripts/fetch_data.py` is meant to download and convert it to `data/reviews.csv`
with `text` and `label` columns. `data/` is gitignored. The fetch is a stub you implement.

## Scaffold

- `src/review_classifier/models.py` — constants (`TEXT_COLUMN`, `LABEL_COLUMN`, `RANDOM_STATE`),
  `LeakageError`, and the result dataclasses (`CleaningReport`, `Split`, `TuningResult`,
  `EvaluationReport`, `BaselineComparison`).
- `src/review_classifier/data.py` — `fetch_dataset`, `load_reviews`, `explore`.
- `src/review_classifier/cleaning.py` — `strip_html`, `clean_reviews`.
- `src/review_classifier/splitting.py` — stratified `split_train_test`, `assert_no_overlap`.
- `src/review_classifier/modeling.py` — `build_pipeline` (TF-IDF + logistic regression),
  `build_baseline`, `tune_pipeline` (`GridSearchCV` on train only).
- `src/review_classifier/evaluation.py` — `evaluate`, `compare_with_baseline`, `format_report`.
- `src/review_classifier/error_analysis.py` — `collect_errors`, `export_errors` (CSV for reading).
- `scripts/fetch_data.py` — thin entry point for the download.
- `tests/conftest.py` — working fixtures: a tiny imbalanced dataset (`clean_reviews_df`) and a
  dirty copy with known HTML, empty, short and duplicate rows (`raw_reviews`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. It includes the
  leakage guards (`test_no_identical_text_in_both_train_and_test_after_clean_then_split`,
  `test_tuning_never_sees_test_texts`, `test_changing_test_labels_does_not_change_tuning_result`,
  `test_vectorizer_is_refit_per_cv_fold_not_once_on_all_train_text`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold (deliverables you write): the error-analysis conclusions in this README
(at least 20 misclassified reviews read and grouped, with what you would change).

Tests marked `live` download the real dataset and are deselected by default
(`uv run pytest -m live` to run them).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv run pytest
uv run ruff format . && uv run ruff check .
uv run mypy
```
