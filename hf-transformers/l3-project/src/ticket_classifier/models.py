"""Plain data types shared by training, inference, the API and the model card."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Ticket:
    """One labelled support ticket. `label` is one of `TrainConfig.labels`."""

    text: str
    label: str


@dataclass(frozen=True)
class SplitMetrics:
    """Metrics of one split. `macro_f1` is in [0, 1]."""

    split: str
    macro_f1: float
    accuracy: float
    num_examples: int


@dataclass(frozen=True)
class TrainResult:
    """Outcome of `train`: where the best checkpoint is and its validation/test metrics."""

    best_checkpoint: str
    validation: SplitMetrics
    test: SplitMetrics
    seed: int


@dataclass(frozen=True)
class Prediction:
    """One classified ticket: the winning label and its softmax probability in [0, 1]."""

    label: str
    probability: float


@dataclass(frozen=True)
class ModelCardData:
    """Facts the model card must state. Every field is required content, not decoration."""

    model_name: str
    base_model: str
    dataset_id: str
    dataset_revision: str
    hyperparameters: dict[str, str | int | float]
    test_metrics: SplitMetrics
    data_description: str
    limitations: list[str] = field(default_factory=list)
