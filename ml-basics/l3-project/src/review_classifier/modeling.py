"""The pipeline, the baseline and cross-validated tuning (train data only)."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline

from review_classifier.models import RANDOM_STATE, TuningResult

# Regularisation strength. scikit-learn 1.10 deprecated `C` of `LogisticRegression` in favour of
# `alpha` (`alpha = 1 / C`; larger alpha = stronger regularisation).
DEFAULT_PARAM_GRID: Mapping[str, Sequence[Any]] = {
    "clf__alpha": [0.1, 1.0, 10.0],
    "tfidf__ngram_range": [(1, 1), (1, 2)],
}


def build_pipeline(alpha: float = 1.0, random_state: int = RANDOM_STATE) -> Pipeline:
    """Return an unfitted `Pipeline`: `TfidfVectorizer` ("tfidf") then `LogisticRegression` ("clf").

    The vectorizer must live inside the pipeline so cross-validation refits it per fold and its
    vocabulary and IDF never see validation or test texts. Step names are part of the contract:
    the param grid addresses them (`clf__alpha`, `tfidf__ngram_range`). Pass `alpha`, not the
    deprecated `C`.
    """
    raise NotImplementedError


def build_baseline(
    strategy: str = "most_frequent", random_state: int = RANDOM_STATE
) -> DummyClassifier:
    """Return an unfitted `DummyClassifier` to compare the model against.

    Raises `ValueError` for a strategy sklearn does not support.
    """
    raise NotImplementedError


def tune_pipeline(
    pipeline: Pipeline,
    train: pd.DataFrame,
    param_grid: Mapping[str, Sequence[Any]] = DEFAULT_PARAM_GRID,
    cv: int = 5,
    scoring: str = "f1_macro",
) -> TuningResult:
    """Pick hyperparameters with `GridSearchCV` using only `train`.

    Takes the train frame, not the whole dataset, so the test set cannot reach the search by
    construction. Stratified folds, fixed seed, `refit=True`. The scoring is a macro metric
    so a majority-class guess does not look good. Raises `ValueError` if `train` lacks the
    `text` or `label` column or has fewer rows per class than `cv` folds.
    """
    raise NotImplementedError
