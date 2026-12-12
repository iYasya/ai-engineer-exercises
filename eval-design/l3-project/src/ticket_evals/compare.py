"""Compare two runs of the same golden set (two prompts or two models)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from ticket_evals.metrics import Metric
from ticket_evals.models import GoldenSet, Run
from ticket_evals.stats import PairedResult


@dataclass(frozen=True)
class Comparison:
    metric: str
    run_a: str
    run_b: str
    paired: PairedResult
    only_a_correct: list[str]  # case ids where A passes and B fails (regressions of B)
    only_b_correct: list[str]  # case ids where B passes and A fails


def compare_runs(
    golden: GoldenSet, run_a: Run, run_b: Run, metrics: Sequence[Metric], seed: int = 0
) -> list[Comparison]:
    """One `Comparison` per metric, paired on case id.

    Raises `ValueError` when the runs were made on different dataset versions or do not cover
    the same case ids. Unparsable predictions count as failures, not as missing.
    """
    raise NotImplementedError


def render_comparison(comparisons: Sequence[Comparison]) -> str:
    """Table with mean difference, CI, p-value and the regression ids per metric. The decision
    itself ("ship B because ...") is a document you write, not generated output."""
    raise NotImplementedError
