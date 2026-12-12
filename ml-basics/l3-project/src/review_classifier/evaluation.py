"""Held-out evaluation and comparison with the baseline."""

from __future__ import annotations

from typing import Any

import pandas as pd

from review_classifier.models import BaselineComparison, EvaluationReport


def evaluate(model: Any, test: pd.DataFrame) -> EvaluationReport:
    """Predict `test["text"]` with a fitted `model` and score against `test["label"]`.

    Per-class precision, recall, F1 and support, macro F1, accuracy and the confusion matrix
    (rows = true, columns = predicted, in `labels` order). Never fits anything. A class the
    model never predicts gets precision 0.0 without a warning or an exception.
    """
    raise NotImplementedError


def compare_with_baseline(
    model: Any, baseline: Any, train: pd.DataFrame, test: pd.DataFrame
) -> BaselineComparison:
    """Fit `baseline` on `train`, evaluate both fitted models on `test`, return the comparison.

    `model` is already fitted (by tuning). Fills `notes` with a plain statement when the
    baseline's accuracy is within a few points of the model's while its macro F1 is far lower,
    which is the "accuracy is misleading" case.
    """
    raise NotImplementedError


def format_report(report: EvaluationReport) -> str:
    """Render per-class metrics and the confusion matrix as printable text (README-ready)."""
    raise NotImplementedError


def format_comparison_table(comparison: BaselineComparison) -> str:
    """Render the README table as Markdown, one row per model (tuned pipeline, then baseline).

    Columns exactly: `model | accuracy | precision_negative | recall_negative | macro_f1`
    (the negative class is `NEGATIVE_LABEL`). The model column names the baseline by its
    strategy, e.g. `DummyClassifier(most_frequent)`. Numbers rounded to 3 decimals.
    """
    raise NotImplementedError
