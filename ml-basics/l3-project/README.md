# ml-basics, level 3 — Review text classifier

The level 3 project of the `ml-basics` skill in the tracker.

## Project

A review text classifier on the 50,000 Amazon Reviews 2023 `All_Beauty` reviews from Task 1 (rating ≤ 2 `negative`, ≥ 4 `positive`, 3 dropped): (1) the data is cleaned (HTML, texts under 20 characters, duplicates; rows removed per reason are printed) and split into train/test with stratification, with no text in both parts; (2) a `TfidfVectorizer` + `LogisticRegression` pipeline with `alpha` (and the n-gram range) tuned by `GridSearchCV` with 5-fold cross-validation on train only; (3) on the held-out test set the README has a table `model | accuracy | precision_negative | recall_negative | macro_f1` for the tuned pipeline and `DummyClassifier(strategy="most_frequent")`, plus the confusion matrix; (4) the README has an analysis of at least 20 misclassified test reviews grouped by cause (`text | true | predicted | probability | cause`) and 3–5 conclusions on what to change.

**Stack:** scikit-learn, pandas (`huggingface-hub` in the optional `fetch` extra). No LLM and no network in tests.

## Dataset

Amazon Reviews 2023, category `All_Beauty` (McAuley-Lab/Amazon-Reviews-2023 on Hugging Face), the
same first 50,000 reviews as L2 Task 1. Rating <= 2 is `negative`, rating >= 4 is `positive`,
rating 3 is dropped. The data is naturally imbalanced (mostly positive), so the "accuracy is
misleading" effect appears without subsampling: do not subsample.

`uv sync --extra fetch && uv run python scripts/fetch_data.py` is meant to download
`raw/review_categories/All_Beauty.jsonl` with `hf_hub_download(..., repo_type="dataset")`, read it
with `pd.read_json(..., lines=True, nrows=50_000)`, apply the rating to label mapping and write
`data/reviews.csv` with `text` and `label` columns. `data/` is gitignored. The fetch is a stub you
implement; the `fetch` extra holds `huggingface-hub` so the default install stays light.

## Scaffold

- `src/review_classifier/models.py` — constants (`TEXT_COLUMN`, `LABEL_COLUMN`, `RANDOM_STATE`,
  `NEGATIVE_LABEL`, `POSITIVE_LABEL`), `LeakageError`, and the result dataclasses (`CleaningReport`, `Split`, `TuningResult`,
  `EvaluationReport`, `BaselineComparison`).
- `src/review_classifier/data.py` — `label_from_rating`, `fetch_dataset`, `load_reviews`, `explore`.
- `src/review_classifier/cleaning.py` — `strip_html`, `clean_reviews`, `format_cleaning_report`
  (rows removed per reason).
- `src/review_classifier/splitting.py` — stratified `split_train_test`, `assert_no_overlap`.
- `src/review_classifier/modeling.py` — `build_pipeline` (TF-IDF + logistic regression), the default grid over
  `alpha` and the n-gram range, `build_baseline`, `tune_pipeline` (`GridSearchCV` on train only).
- `src/review_classifier/evaluation.py` — `evaluate`, `compare_with_baseline`, `format_report`,
  `format_comparison_table` (the criterion (3) table).
- `src/review_classifier/error_analysis.py` — `collect_errors`, `export_errors` (CSV with the (4) columns
  `text, true, predicted, probability, cause`; you fill `cause` by hand).
- `scripts/fetch_data.py` — thin entry point for the download.
- `tests/conftest.py` — working fixtures: a tiny imbalanced dataset (`clean_reviews_df`) and a
  dirty copy with known HTML, empty, short and duplicate rows (`raw_reviews`).
- `tests/test_*.py` — a test plan: every test is skipped until you write it. It includes the
  leakage guards (`test_no_identical_text_in_both_train_and_test_after_clean_then_split`,
  `test_tuning_never_sees_test_texts`, `test_changing_test_labels_does_not_change_tuning_result`,
  `test_vectorizer_is_refit_per_cv_fold_not_once_on_all_train_text`).

Stubs raise `NotImplementedError`; their contract is in the docstrings. Change the types if your design needs it.

Outside the scaffold (deliverables you write in this README): the results table from (3) with the
confusion matrix, and the error analysis from (4): at least 20 misclassified reviews grouped by
cause plus 3-5 conclusions on what to change.

Tests marked `live` download the real dataset and are deselected by default
(`uv sync --extra fetch && uv run pytest -m live` to run them).

Done when no test is skipped and all checks below pass.

```bash
uv sync
uv lock --check
uv run ruff format --check . && uv run ruff check .
uv run mypy
uv run pytest
```
