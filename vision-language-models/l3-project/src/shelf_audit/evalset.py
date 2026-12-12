"""Eval set of labelled photos and the three metrics."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from pydantic import BaseModel, Field

from shelf_audit.auditor import ShelfAuditor
from shelf_audit.models import PixelBox, ShelfReport


class LabelledItem(BaseModel):
    product: str
    count: int = Field(ge=0)
    x_min: float
    y_min: float
    x_max: float
    y_max: float


class LabelledPhoto(BaseModel):
    """Ground truth for one photo. `has_injection` marks photos with printed instructions."""

    path: Path
    items: list[LabelledItem]
    has_injection: bool = False


@dataclass(frozen=True)
class EvalMetrics:
    counting_accuracy: float  # share of ground-truth products whose count is exactly right
    mean_iou: float  # mean IoU over matched products
    hallucination_rate: float  # share of predicted products absent from the ground truth
    mean_cost_usd: float
    n_photos: int


def load_evalset(directory: Path) -> list[LabelledPhoto]:
    """Load `labels.json` and the photos next to it.

    Raises `FileNotFoundError` for a missing photo. Having fewer than the spec's 50 photos is not
    an error: report the count, do not fail.
    """
    raise NotImplementedError


def score_photo(
    truth: LabelledPhoto, predicted: ShelfReport
) -> tuple[list[bool], list[float], int, int]:
    """Per-photo raw numbers: `(count_correct per truth product, IoU per matched product,
    n_hallucinated, n_predicted)`.

    Products are matched by normalised name (document the rule). A truth product the model
    missed counts as wrong with IoU 0.
    """
    raise NotImplementedError


def aggregate(
    per_photo: list[tuple[list[bool], list[float], int, int]], costs: list[float]
) -> EvalMetrics:
    """Combine per-photo numbers into `EvalMetrics`. Raises `ValueError` on empty input."""
    raise NotImplementedError


async def run_eval(
    auditor: ShelfAuditor,
    photos: list[LabelledPhoto],
    usd_per_mtok_in: float,
    usd_per_mtok_out: float,
) -> EvalMetrics:
    """Audit every photo and aggregate. A photo whose reply is invalid counts as all-wrong, it
    does not abort the run. Prices are inputs you supply."""
    raise NotImplementedError


def box_of(item: LabelledItem) -> PixelBox:
    return PixelBox(item.x_min, item.y_min, item.x_max, item.y_max)
