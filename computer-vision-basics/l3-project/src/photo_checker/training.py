"""Training entry points. They need the `vision` extra: import torch/timm inside the functions."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

from photo_checker.models import PhotoRecord, Split
from photo_checker.preprocessing import PreprocessSpec

if TYPE_CHECKING:
    import torch


@dataclass(frozen=True, slots=True)
class ClassifierConfig:
    timm_model: str = "resnet50"
    epochs: int = 5
    batch_size: int = 32
    learning_rate: float = 1e-4
    seed: int = 0
    pretrained: bool = True  # False in tests: no weight download


@dataclass(frozen=True, slots=True)
class ClassifierReport:
    categories: list[str]
    test_macro_f1: float
    checkpoint: Path


def macro_f1(y_true: list[str], y_pred: list[str]) -> float:
    """Unweighted mean of per-class F1 over every class in `y_true` or `y_pred`; a class with
    no true and no predicted samples is not counted. Raises `ValueError` on length mismatch or
    empty input. Implement it yourself, then cross-check with scikit-learn in a scratch script."""
    raise NotImplementedError


class PhotoDataset:
    """The training-side data path (a `torch.utils.data.Dataset` by duck typing).

    `__getitem__` reads `image_root / record.path`, calls `preprocessing.load_image` and
    `preprocessing.preprocess(image, spec)` and returns `(tensor, category_index)`, where the
    index is the position of `record.category` in `categories`. The tensor-equality test compares
    this tensor with the one `PhotoChecker.check` feeds the model for the same file bytes.
    Raises `KeyError` for a category missing from `categories`.
    """

    def __init__(
        self,
        records: Sequence[PhotoRecord],
        image_root: Path,
        spec: PreprocessSpec,
        categories: Sequence[str],
    ) -> None:
        raise NotImplementedError

    def __len__(self) -> int:
        raise NotImplementedError

    def __getitem__(self, index: int) -> tuple[torch.Tensor, int]:
        raise NotImplementedError


def train_classifier(
    split: Split, image_root: Path, config: ClassifierConfig, out_dir: Path
) -> ClassifierReport:
    """Fine-tune a timm model on `split.train`, select on `split.val`, report macro F1 on
    `split.test` once. Feeds the model through `PhotoDataset(records, image_root, spec, ...)`, so
    training and serving share one preprocessing code path. The checkpoint stores the timm model
    name, `categories`, the `PreprocessSpec` and the weights (what `inference.load_classifier`
    needs). Raises `ValueError` if the split leaks sellers (before importing torch)."""
    raise NotImplementedError


def train_detector(split: Split, image_root: Path, out_dir: Path) -> Path:
    """Fine-tune a detector (for example a torchvision Faster R-CNN) for the labels in
    `DetectionLabel` on `split.train`, using each record's `boxes` as ground truth and
    `split.val` for model selection; `split.test` stays held out for `evaluate_detector`.
    Returns the checkpoint path; the checkpoint also stores the label names, the
    `PreprocessSpec` and the score threshold (what `inference.load_detector` needs). How you
    store the box labels on disk is your choice; document it in the README."""
    raise NotImplementedError
