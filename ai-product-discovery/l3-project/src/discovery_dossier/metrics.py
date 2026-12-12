"""Quality, latency and cost numbers for one run, and a side-by-side comparison."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from discovery_dossier.models import LabelledExample, Pricing, RunResult


@dataclass(frozen=True)
class LabelStats:
    label: str
    precision: float | None  # None when the system never predicted this label
    recall: float | None  # None when the label has no examples
    support: int


@dataclass(frozen=True)
class RunMetrics:
    system: str
    pass_rate: float  # exact-match accuracy; an abstention or error counts as a miss
    abstain_rate: float
    per_label: list[LabelStats]
    p50_latency_s: float
    p95_latency_s: float
    cost_per_task: float | None  # None for a system without token pricing (the baseline)


def percentile(values: Sequence[float], q: float) -> float:
    """Nearest-rank percentile, `q` in [0, 1]. `ValueError` on empty input or `q` out of range."""
    raise NotImplementedError


def cost_per_task(run: RunResult, pricing: Pricing) -> float:
    """Mean cost of one task from token usage and `pricing`. `ValueError` if no predictions."""
    raise NotImplementedError


def compute_metrics(
    run: RunResult, examples: Sequence[LabelledExample], pricing: Pricing | None = None
) -> RunMetrics:
    """Score `run` against `examples` (matched by id).

    Raises `ValueError` if the run does not cover exactly the ids in `examples`.
    """
    raise NotImplementedError


def paired_differences(
    baseline: RunResult, candidate: RunResult, examples: Sequence[LabelledExample]
) -> tuple[list[str], list[str]]:
    """Ids the candidate got right and the baseline wrong, then the reverse.

    This is the comparison the dossier needs on the same examples, not two separate averages.
    """
    raise NotImplementedError
