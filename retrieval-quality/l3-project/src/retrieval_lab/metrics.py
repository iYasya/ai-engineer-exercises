"""Offline retrieval metrics. `ranked` is chunk ids best first; `relevant` maps id -> grade."""

from __future__ import annotations

from collections.abc import Mapping, Sequence


def recall_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int) -> float:
    """Share of relevant ids found in the top `k`. No relevant ids -> raise `ValueError`."""
    raise NotImplementedError


def reciprocal_rank(ranked: Sequence[str], relevant: Mapping[str, int], k: int = 10) -> float:
    """1 / rank of the first relevant id within the top `k`, else 0.0 (averaged = MRR@k)."""
    raise NotImplementedError


def ndcg_at_k(ranked: Sequence[str], relevant: Mapping[str, int], k: int = 10) -> float:
    """nDCG@k with graded gains; ideal ordering from `relevant`. Result is within [0, 1].
    Document the gain formula you pick (linear `rel` or `2**rel - 1`)."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """The `q`-th percentile (0-100) of `values`, used for p95 latency. Empty -> `ValueError`."""
    raise NotImplementedError
