"""Stratified train/test split and the leakage guard."""

from __future__ import annotations

import pandas as pd

from review_classifier.models import RANDOM_STATE, Split


def split_train_test(
    df: pd.DataFrame, test_size: float = 0.2, random_state: int = RANDOM_STATE
) -> Split:
    """Split cleaned reviews into train and test, stratified by `label`.

    Deterministic for a fixed `random_state`. Class proportions in both parts match the
    full data up to rounding. Raises `ValueError` if a class has too few rows to be present
    in both parts. Call `assert_no_overlap` on the result before returning it.
    """
    raise NotImplementedError


def assert_no_overlap(train: pd.DataFrame, test: pd.DataFrame) -> None:
    """Raise `LeakageError` if any identical text appears in both `train` and `test`.

    Compare texts after the same normalisation cleaning uses (case and whitespace), so a
    near-copy that differs only in spacing is still caught.
    """
    raise NotImplementedError
