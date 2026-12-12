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
    `torch.no_grad()` and maps argmax indices to breed names (score = softmax probability).

    The checkpoint holds the timm model name, the ordered breeds, the `PreprocessSpec` used
    in training and the weights, so serving uses exactly the training spec. Build the model with
    `pretrained=False` and load the weights: no network. Imports torch/timm lazily. Raises
    `FileNotFoundError` for a missing checkpoint and `ValueError` for one missing those fields.
    """
    raise NotImplementedError


def load_detector(device: str = "cpu", score_threshold: float = 0.5) -> Detector:
    """The real `Detector`: wrap the pretrained torchvision `fasterrcnn_resnet50_fpn_v2` (task 5;
    no training in this project) in an adapter whose `detect` returns, per row, only the cat and
    dog detections (COCO label ids 17 and 18, see `COCO_CAT_DOG_IDS`) with `score >=
    score_threshold`, as `Detection`s in MODEL-INPUT pixels. Its `spec` is the weights' own
    transform (torchvision detectors take [0, 1] tensors and normalise inside: mean 0, std 1).
    The first call downloads the COCO weights, so tests that use it carry the `live` marker.
    torch/torchvision are imported lazily."""
    raise NotImplementedError


class NoAnimalError(ValueError):
    """The photo has no cat or dog above the detector's score threshold: the listing is rejected."""


class PhotoChecker:
    """Runs both models on one uploaded image and returns original-image coordinates."""

    def __init__(
        self, classifier: Classifier, detector: Detector, animal_threshold: float = 0.5
    ) -> None:
        self.classifier = classifier
        self.detector = detector
        self.animal_threshold = animal_threshold

    def check(self, data: bytes) -> CheckResponse:
        """Decode (EXIF-aware), preprocess with each model's own spec via `preprocess`, run both,
        map detection boxes back with `to_original_coords`. Returns the breed and the cat/dog boxes
        in the original image's pixels.

        Raises `ValueError` for undecodable input and `NoAnimalError` when no detection with
        `score >= animal_threshold` remains (the classifier result is then not returned).
        Detections whose box falls outside the image are dropped, not raised.
        """
        raise NotImplementedError
