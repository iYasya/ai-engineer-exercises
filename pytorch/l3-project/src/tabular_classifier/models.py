"""Result types shared by training, evaluation and inference."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass(frozen=True)
class EpochMetrics:
    """What one epoch produced; the loss curve is the list of these."""

    epoch: int  # 1-based
    train_loss: float
    val_loss: float
    val_accuracy: float


@dataclass(frozen=True)
class TrainingResult:
    """Outcome of `train`. `history` holds every epoch of the run, including epochs restored
    from a checkpoint when the run was resumed, so a resumed run and an uninterrupted run can be
    compared field by field."""

    history: list[EpochMetrics]
    best_checkpoint: Path
    device: str  # the device actually used, e.g. "cpu" or "cuda"
    resumed_from_epoch: int | None = None


@dataclass(frozen=True)
class ClassificationMetrics:
    accuracy: float
    macro_f1: float
    confusion_matrix: list[list[int]] = field(default_factory=list)


@dataclass(frozen=True)
class BaselineComparison:
    """Test-set metrics of the PyTorch model next to a scikit-learn baseline on the same split."""

    torch_model: ClassificationMetrics
    baseline_name: str
    baseline: ClassificationMetrics

    def to_markdown(self) -> str:
        """A table with the columns model | accuracy | macro F1 and one row per model, ready
        to paste into the README."""
        raise NotImplementedError
