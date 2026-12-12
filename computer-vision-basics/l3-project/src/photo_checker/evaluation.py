"""Detector evaluation and error analysis."""

from __future__ import annotations

from collections.abc import Sequence

from photo_checker.models import (
    Box,
    ClassPrediction,
    Detection,
    DetectorScores,
    ErrorCause,
    ErrorExample,
    PhotoRecord,
)


def evaluate_detector(
    predictions: Sequence[Sequence[Detection]],
    ground_truth: Sequence[Sequence[Detection]],
) -> DetectorScores:
    """mAP@0.5 and mAP@0.5:0.95 plus per-class AP over a held-out set, via torchmetrics
    `MeanAveragePrecision` (imported lazily; it also needs a COCO backend, `pycocotools` or
    `faster-coco-eval`, see the README). One inner sequence per image, same order in both
    arguments (ground-truth `score` is ignored). Raises `ValueError` on length mismatch."""
    raise NotImplementedError


def classify_error(
    predicted: Sequence[Detection],
    truth: Sequence[Detection],
    *,
    iou_threshold: float = 0.5,
    loose_iou: float = 0.75,
) -> ErrorCause | None:
    """The dominant detector failure for one image, or None if there is none. A matched box with
    IoU in `[iou_threshold, loose_iou)` is LOOSE_BOX; unmatched truth is MISSED_*; unmatched
    prediction is FALSE_WATERMARK. State your tie-break order in this docstring once chosen."""
    raise NotImplementedError


def collect_errors(
    record: PhotoRecord, prediction: ClassPrediction, detections: Sequence[Detection]
) -> list[ErrorExample]:
    """Every error for one held-out photo, the input of `worst_examples`.

    WRONG_CATEGORY when `prediction.category != record.category` (severity grows with
    `prediction.score`: a confident mistake is worse); plus the detector cause from
    `classify_error(detections, record.boxes)` when there is one. `detections` are in the
    original image's pixels, like `record.boxes`. Define the detector severity scale and keep it
    comparable with the classifier one; document both here. Empty list for a clean photo."""
    raise NotImplementedError


def worst_examples(examples: Sequence[ErrorExample], limit: int = 20) -> list[ErrorExample]:
    """The `limit` highest-severity examples, worst first; ties broken by path for determinism."""
    raise NotImplementedError


def render_report(examples: Sequence[ErrorExample]) -> str:
    """Markdown report: one section per `ErrorCause` that occurs (largest group first), each
    listing its examples with path and note. Returns a short 'no errors' text for empty input."""
    raise NotImplementedError


def box_area(box: Box) -> float:
    """Area of an `xyxy` box; 0.0 for degenerate boxes."""
    raise NotImplementedError
