"""Plain data types shared by every module. Boxes are always `xyxy` in pixels."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import StrEnum

from pydantic import BaseModel


@dataclass(frozen=True, slots=True)
class Box:
    """Axis-aligned box in `xyxy` pixel coordinates: `x1 < x2`, `y1 < y2`, origin top-left."""

    x1: float
    y1: float
    x2: float
    y2: float


class DetectionLabel(StrEnum):
    PRODUCT = "product"
    WATERMARK = "watermark"


@dataclass(frozen=True, slots=True)
class Detection:
    label: DetectionLabel
    score: float
    box: Box


@dataclass(frozen=True, slots=True)
class ClassPrediction:
    category: str
    score: float


@dataclass(frozen=True, slots=True)
class PhotoRecord:
    """One labelled photo. `seller_id` is the grouping key for the split.

    `boxes` is the detector ground truth (product / watermark) in the ORIGINAL, EXIF-oriented
    image's pixels; `score` is ignored for ground truth. Empty for photos without box labels.
    """

    path: str
    seller_id: str
    category: str
    boxes: tuple[Detection, ...] = ()


@dataclass(frozen=True, slots=True)
class Split:
    train: list[PhotoRecord]
    val: list[PhotoRecord]
    test: list[PhotoRecord]


@dataclass(frozen=True, slots=True)
class DetectorScores:
    """Held-out detector metrics, as reported by torchmetrics `MeanAveragePrecision`."""

    map_50: float
    map_50_95: float
    per_class_ap: dict[str, float] = field(default_factory=dict)


class ErrorCause(StrEnum):
    """Why a photo was handled badly. Extend if your 20 worst examples need more causes."""

    WRONG_CATEGORY = "wrong_category"
    MISSED_WATERMARK = "missed_watermark"
    FALSE_WATERMARK = "false_watermark"
    LOOSE_BOX = "loose_box"
    MISSED_PRODUCT = "missed_product"


@dataclass(frozen=True, slots=True)
class ErrorExample:
    path: str
    cause: ErrorCause
    severity: float  # higher is worse; the report sorts by it
    note: str = ""


class DetectionOut(BaseModel):
    label: DetectionLabel
    score: float
    box: list[float]  # [x1, y1, x2, y2] in the ORIGINAL image's pixels


class CheckResponse(BaseModel):
    category: str
    category_score: float
    detections: list[DetectionOut]
    width: int  # original size after EXIF orientation is applied
    height: int
