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
    """The two animals the checker cares about. COCO category ids: cat = 17, dog = 18."""

    CAT = "cat"
    DOG = "dog"


COCO_CAT_DOG_IDS: dict[int, DetectionLabel] = {17: DetectionLabel.CAT, 18: DetectionLabel.DOG}


@dataclass(frozen=True, slots=True)
class Detection:
    label: DetectionLabel
    score: float
    box: Box


@dataclass(frozen=True, slots=True)
class ClassPrediction:
    breed: str
    score: float


@dataclass(frozen=True, slots=True)
class PhotoRecord:
    """One Oxford-IIIT Pets photo: its path, breed (37 classes) and species (cat or dog).

    `boxes` is optional ground truth in the ORIGINAL, EXIF-oriented image's pixels (for example
    the head boxes from the Pets annotations); `score` is ignored for ground truth. Empty when
    you do not load them.
    """

    path: str
    breed: str
    species: DetectionLabel
    boxes: tuple[Detection, ...] = ()


@dataclass(frozen=True, slots=True)
class DetectionSample:
    """One COCO val2017 image that contains cats or dogs, with its ground-truth boxes
    (`xyxy`, original pixels, `score` ignored). Input of `evaluate_detector`."""

    path: str
    boxes: tuple[Detection, ...]


@dataclass(frozen=True, slots=True)
class Split:
    """`val` is stratified out of the official trainval; `test` is the official test split."""

    train: list[PhotoRecord]
    val: list[PhotoRecord]
    test: list[PhotoRecord]


@dataclass(frozen=True, slots=True)
class DetectorScores:
    """Detector metrics on the COCO val2017 cat/dog images, from torchmetrics
    `MeanAveragePrecision`; `per_class_ap` has the keys "cat" and "dog"."""

    map_50: float
    map_50_95: float
    per_class_ap: dict[str, float] = field(default_factory=dict)


class ErrorCause(StrEnum):
    """Why a photo was handled badly. Extend if your 20 worst examples need more causes."""

    WRONG_BREED = "wrong_breed"
    MISSED_ANIMAL = "missed_animal"
    EXTRA_ANIMAL = "extra_animal"
    LOOSE_BOX = "loose_box"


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
    breed: str
    breed_score: float
    detections: list[DetectionOut]
    width: int  # original size after EXIF orientation is applied
    height: int
