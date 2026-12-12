"""Model interfaces and the service that combines them. Real models live behind Protocols so the
default tests run with the fakes in `fakes.py`."""

from __future__ import annotations

from pathlib import Path
from typing import TYPE_CHECKING, Protocol

from photo_checker.models import CheckResponse, ClassPrediction, Detection
from photo_checker.preprocessing import PreprocessSpec

if TYPE_CHECKING:
    import torch


class Classifier(Protocol):
    spec: PreprocessSpec

    def predict(self, batch: torch.Tensor) -> list[ClassPrediction]:
        """`batch` is `(N, 3, H, W)` already preprocessed; one prediction per row."""
        ...


class Detector(Protocol):
    spec: PreprocessSpec

    def detect(self, batch: torch.Tensor) -> list[list[Detection]]:
        """One list of detections per row, boxes in MODEL-INPUT pixels (`xyxy`)."""
        ...


def load_classifier(checkpoint: Path, device: str = "cpu") -> Classifier:
    """The real `Classifier`: rebuild the timm model from a checkpoint written by
    `training.train_classifier` and return an adapter whose `predict` runs it in eval mode under
    `torch.no_grad()` and maps argmax indices to category names (score = softmax probability).

    The checkpoint holds the timm model name, the ordered categories, the `PreprocessSpec` used
    in training and the weights, so serving uses exactly the training spec. Build the model with
    `pretrained=False` and load the weights: no network. Imports torch/timm lazily. Raises
    `FileNotFoundError` for a missing checkpoint and `ValueError` for one missing those fields.
    """
    raise NotImplementedError


def load_detector(checkpoint: Path, device: str = "cpu") -> Detector:
    """The real `Detector`: rebuild the model saved by `training.train_detector` (weights, label
    names, `PreprocessSpec`, score threshold) and return an adapter whose `detect` returns boxes
    in MODEL-INPUT pixels. No weight download; torch/torchvision imported lazily. Raises
    `FileNotFoundError` for a missing checkpoint."""
    raise NotImplementedError


class PhotoChecker:
    """Runs both models on one uploaded image and returns original-image coordinates."""

    def __init__(self, classifier: Classifier, detector: Detector) -> None:
        self.classifier = classifier
        self.detector = detector

    def check(self, data: bytes) -> CheckResponse:
        """Decode (EXIF-aware), preprocess with each model's own spec via `preprocess`, run both,
        map detection boxes back with `to_original_coords`.

        Raises `ValueError` for undecodable input. Detections whose box falls outside the image
        are dropped, not raised.
        """
        raise NotImplementedError
