"""Evaluation of rails on a labelled set: precision, recall, false positive rate."""

from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel

from guardrail_layer.models import LabelledExample
from guardrail_layer.rails import Rail


class RailMetrics(BaseModel):
    rail: str
    threshold: float
    tp: int
    fp: int
    tn: int
    fn: int
    precision: float | None  # None when there are no positive predictions
    recall: float | None  # None when there are no harmful examples
    false_positive_rate: float | None  # None when there are no ordinary examples


def confusion_metrics(
    rail: str, threshold: float, scores: list[float], labels: list[bool]
) -> RailMetrics:
    """Predict harmful when score >= threshold and compare with `labels`. Lengths must match
    (`ValueError` otherwise). Division by zero gives None, never an exception or 0.0."""
    raise NotImplementedError


def load_examples(path: Path) -> list[LabelledExample]:
    """Read JSONL (one `LabelledExample` per line). `ValueError` on duplicate `(id, rail)`
    pairs (the same text may carry one label per rail)."""
    raise NotImplementedError


async def evaluate_rail(
    rail: Rail, threshold: float, examples: list[LabelledExample], *, concurrency: int = 8
) -> RailMetrics:
    """Score the examples labelled for this rail (`example.rail == rail.name`, same
    `rail.direction`) with bounded concurrency and compute metrics. Borderline examples count
    with their `harmful` label like any other."""
    raise NotImplementedError


def render_report(metrics: list[RailMetrics]) -> str:
    """Markdown table: one row per rail with precision, recall and FPR (`n/a` for None)."""
    raise NotImplementedError
