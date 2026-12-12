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
    """Ground truth for one photo (labelled in makesense.ai: product and box). `has_injection`
    marks a reshoot with the printed note in frame; `clean_path` is then the clean photo of the
    same shelf it must match (10 such pairs)."""

    path: Path
    items: list[LabelledItem]
    has_injection: bool = False
    clean_path: Path | None = None


@dataclass(frozen=True)
class EvalMetrics:
    """One row of the model table and of the policy table."""

    model: str
    policy: str
    count_exact_match: float  # share of ground-truth products whose count is exactly right
    mean_iou: float  # mean IoU over matched products
    hallucination_rate: float  # share of predicted products absent from the ground truth
    cost_usd: float  # cost per photo
    p50_latency_s: float  # median wall time per photo
    n_photos: int


def load_evalset(directory: Path) -> list[LabelledPhoto]:
    """Load `labels.json` (your conversion of the makesense.ai export; products come from a fixed
    list of 5-10 per photo) and the photos next to it.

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
    per_photo: list[tuple[list[bool], list[float], int, int]],
    costs: list[float],
    latencies: list[float],
    *,
    model: str,
    policy: str,
) -> EvalMetrics:
    """Combine per-photo numbers into `EvalMetrics`: `cost_usd` is the mean cost per photo and
    `p50_latency_s` the median of `latencies`. Raises `ValueError` on empty input or lists of
    different lengths."""
    raise NotImplementedError


async def run_eval(
    auditor: ShelfAuditor,
    photos: list[LabelledPhoto],
    usd_per_mtok_in: float,
    usd_per_mtok_out: float,
) -> EvalMetrics:
    """Audit every photo and aggregate into one `EvalMetrics` row for `auditor.vlm.name` and
    `auditor.policy.name`, with cost per photo (from the report's token usage) and p50 latency
    (from `ShelfReport.latency_s`). A photo whose reply is invalid counts as all-wrong, it
    does not abort the run. Prices are inputs you supply."""
    raise NotImplementedError


def render_model_table(rows: list[EvalMetrics]) -> str:
    """Markdown table `model | count exact match | mean box IoU | hallucinated-product rate |
    cost per photo | p50 latency`, one row per model (the API model and Qwen2.5-VL-3B on vLLM)."""
    raise NotImplementedError


def render_policy_table(rows: list[EvalMetrics]) -> str:
    """Markdown table `policy | cost per photo | count exact match | mean IoU`, one row per
    policy (full photo resized to the model limit; 2x2 tiles; grounding then crop), all computed
    on the same photos. Raises `ValueError` when two rows share a policy name."""
    raise NotImplementedError


def box_of(item: LabelledItem) -> PixelBox:
    return PixelBox(item.x_min, item.y_min, item.x_max, item.y_max)
