"""Metric report: every metric overall and per tag value, each with a 95% CI, plus the
`ticket-evals` command."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from ticket_evals.metrics import Metric
from ticket_evals.models import GoldenSet, Run
from ticket_evals.stats import Interval


@dataclass(frozen=True)
class MetricRow:
    metric: str
    tag: str | None  # "segment", "difficulty", "source"; None for the overall row
    value: str | None  # the tag value; None for the overall row
    interval: Interval


def score_run(golden: GoldenSet, run: Run, metrics: Sequence[Metric]) -> dict[str, list[float]]:
    """Per-case scores for each metric name, in `golden.cases` order.

    Raises `ValueError` when the run's `dataset_version` differs from the golden set's or a case
    has no prediction (a silent skip would shrink the denominator).
    """
    raise NotImplementedError


def build_report(
    golden: GoldenSet, scores: dict[str, list[float]], seed: int = 0
) -> list[MetricRow]:
    """One overall row per metric, plus one row per (tag, tag value) group, each with a 95%
    bootstrap CI. Groups with fewer than 5 cases are still reported but `interval.n` shows why
    the interval is wide."""
    raise NotImplementedError


def render_report(rows: Sequence[MetricRow]) -> str:
    """A text/markdown table: metric, slice, estimate, CI, n. Deterministic ordering."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """`ticket-evals report --golden eval/golden_v1.jsonl --run runs/prompt-v1.json`.
    Prints the report and returns 0; returns 2 and prints a message for bad input."""
    raise NotImplementedError
