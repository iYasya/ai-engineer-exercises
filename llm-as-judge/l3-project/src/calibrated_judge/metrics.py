"""Pure statistics: confusion matrix, TPR/TNR and bootstrap confidence intervals."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Confusion:
    tp: int  # human pass, judge pass
    fn: int  # human pass, judge fail
    tn: int  # human fail, judge fail
    fp: int  # human fail, judge pass


@dataclass(frozen=True, slots=True)
class Interval:
    estimate: float
    low: float
    high: float
    confidence: float = 0.95


def confusion(human: list[bool], judge: list[bool]) -> Confusion:
    """Raises `ValueError` if the lists differ in length or are empty."""
    raise NotImplementedError


def tpr(c: Confusion) -> float:
    """tp / (tp + fn). Raises `ValueError` when there are no human-pass examples."""
    raise NotImplementedError


def tnr(c: Confusion) -> float:
    """tn / (tn + fp). Raises `ValueError` when there are no human-fail examples."""
    raise NotImplementedError


def bootstrap_interval(
    human: list[bool],
    judge: list[bool],
    statistic: str,
    *,
    resamples: int = 2000,
    confidence: float = 0.95,
    seed: int = 0,
) -> Interval:
    """Percentile bootstrap over (human, judge) pairs for `statistic` in {"tpr", "tnr"}.
    Deterministic for a given seed. Resamples where the statistic is undefined are redrawn or
    skipped (document which)."""
    raise NotImplementedError
