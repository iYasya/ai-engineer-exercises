"""Synthetic vs real-only baseline on a downstream metric (criterion 4)."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol

from support_synth.models import Example


class DownstreamTask(Protocol):
    def score(self, train: Sequence[Example], seed: int) -> float:
        """Train or prompt on `train`, evaluate on the real held-out set, return the metric
        (higher is better), for one random seed. The real implementation is yours (fine-tune,
        few-shot selection, retrieval index...); tests use a fake."""
        ...


@dataclass(frozen=True, slots=True)
class Comparison:
    baseline_mean: float
    augmented_mean: float
    delta: float  # augmented - baseline
    delta_ci: tuple[float, float]  # bootstrap 95% interval of the delta over seeds
    seeds: int


def bootstrap_ci(
    values: Sequence[float], *, iterations: int = 2000, seed: int = 0
) -> tuple[float, float]:
    """Percentile 95% interval of the mean of `values`. Deterministic for a seed. Raises
    `ValueError` on an empty input."""
    raise NotImplementedError


def compare(
    task: DownstreamTask,
    real_train: Sequence[Example],
    synthetic: Sequence[Example],
    *,
    seeds: Sequence[int],
) -> Comparison:
    """Score `real_train` (baseline) and `real_train + synthetic` (augmented) with the same
    seeds and the same evaluation set, then summarise the paired per-seed differences. The
    synthetic set must not be scored alone as 'the result'. Raises `ValueError` on fewer than
    3 seeds (an interval over one or two runs says nothing)."""
    raise NotImplementedError
