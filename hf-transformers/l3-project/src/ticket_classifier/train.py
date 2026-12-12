"""Config-driven training with `Trainer`."""

from __future__ import annotations

from ticket_classifier.config import TrainConfig
from ticket_classifier.models import TrainResult


def set_reproducible_seed(seed: int) -> None:
    """Seed python, numpy and torch (and `transformers.set_seed`) so a re-run with the same
    config gives macro F1 within 1 percentage point. Import torch lazily."""
    raise NotImplementedError


def build_training_arguments(config: TrainConfig) -> dict[str, object]:
    """Keyword arguments for `TrainingArguments` derived from `config`: evaluation and saving
    every epoch, `load_best_model_at_end=True`, `metric_for_best_model="macro_f1"`, the seed
    and `output_dir`. Returned as a dict so it is testable without importing transformers."""
    raise NotImplementedError


def train(config: TrainConfig) -> TrainResult:
    """Fine-tune `config.base_model` (at its pinned revision) for sequence classification
    and evaluate the best checkpoint on validation and test splits.

    Raises `ValueError` for an unpinned or empty revision. Imports torch/transformers lazily.
    """
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI entry point (the `train-ticket-classifier` script):
    `uv run train-ticket-classifier --config path.yaml`. Loads the config (non-zero exit on an
    invalid one, before anything is downloaded), calls `train` and prints the test macro F1.
    Returns the process exit code."""
    raise NotImplementedError


def reproducibility_gap(first: TrainResult, second: TrainResult) -> float:
    """Absolute difference of test macro F1 between two runs, in percentage points."""
    raise NotImplementedError
