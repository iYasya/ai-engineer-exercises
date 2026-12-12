"""Test-set metrics and the scikit-learn baseline."""

from __future__ import annotations

from pathlib import Path

import torch

from tabular_classifier.config import TrainConfig
from tabular_classifier.data import Splits
from tabular_classifier.models import BaselineComparison, ClassificationMetrics


def compute_metrics(
    y_true: list[int] | torch.Tensor, y_pred: list[int] | torch.Tensor
) -> ClassificationMetrics:
    """Accuracy, macro F1 and the confusion matrix (rows = true class, columns = predicted)."""
    raise NotImplementedError


def evaluate_checkpoint(checkpoint_path: Path, splits: Splits) -> ClassificationMetrics:
    """Load the checkpoint, predict the test split (eval mode, no grad) and return its metrics."""
    raise NotImplementedError


def fit_baseline(splits: Splits) -> ClassificationMetrics:
    """Fit a scikit-learn model (e.g. `LogisticRegression`) on the train split and score it on
    the test split. The features are the already standardised arrays from `splits`, so both
    models see the same data."""
    raise NotImplementedError


def compare_with_baseline(config: TrainConfig, checkpoint_path: Path) -> BaselineComparison:
    """Load the splits from `config`, evaluate the checkpoint and the baseline on the same test
    set and return both."""
    raise NotImplementedError
