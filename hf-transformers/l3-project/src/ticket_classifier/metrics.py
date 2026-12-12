"""Metrics for `Trainer(compute_metrics=...)`."""

from __future__ import annotations

from collections.abc import Sequence

import numpy as np
from numpy.typing import NDArray


def macro_f1(y_true: Sequence[int], y_pred: Sequence[int], num_classes: int) -> float:
    """Unweighted mean of per-class F1 over `num_classes` classes.

    A class with no true and no predicted examples counts as F1 = 0.0 (document your choice if
    you differ). Lengths must match, else `ValueError`. Do not call scikit-learn: compute it.
    """
    raise NotImplementedError


def compute_metrics(eval_pred: tuple[NDArray[np.float32], NDArray[np.int64]]) -> dict[str, float]:
    """`Trainer` callback: `eval_pred` is `(logits, label_ids)`; returns at least `macro_f1`
    and `accuracy`. Predictions are the argmax over the last axis of the logits."""
    raise NotImplementedError
