"""Pure metric functions."""

from __future__ import annotations

from collections.abc import Sequence


def recall_at_k(retrieved: Sequence[str], relevant: Sequence[str], k: int = 5) -> float:
    """Share of `relevant` sources found among the first `k` retrieved sources (duplicates in
    `retrieved` count once). Raises `ValueError` when `relevant` is empty (negative cases have no
    recall) or `k < 1`."""
    raise NotImplementedError


def context_precision(retrieved: Sequence[str], relevant: Sequence[str], k: int = 5) -> float:
    """Rank-aware precision of the top `k`: mean of precision@i over the ranks i where a relevant
    source appears; 0.0 when none does. Relevant hits at the top score higher than at the bottom."""
    raise NotImplementedError


def refusal_rate(correct: Sequence[bool]) -> float:
    """Share of correct refusals among negative cases; raises `ValueError` on empty input."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolated percentile, `q` in [0, 100]; raises `ValueError` on empty input."""
    raise NotImplementedError


def bootstrap_interval(
    values: Sequence[float], *, confidence: float = 0.95, resamples: int = 1000, seed: int = 0
) -> tuple[float, float]:
    """Percentile bootstrap confidence interval of the mean; deterministic for a given `seed`."""
    raise NotImplementedError
