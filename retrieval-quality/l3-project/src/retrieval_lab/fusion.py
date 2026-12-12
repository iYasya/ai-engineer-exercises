"""Rank fusion."""

from __future__ import annotations

from collections.abc import Sequence


def reciprocal_rank_fusion(
    rankings: Sequence[Sequence[str]], k: int = 60
) -> list[tuple[str, float]]:
    """Merge ranked lists of chunk ids: score(id) = sum over lists of 1 / (k + rank), rank 1-based.

    Returns `(id, score)` best first. An id missing from a list contributes nothing for it.
    Ties break by id so the output is deterministic. Empty input gives `[]`.
    Raises `ValueError` when `k < 0`.
    """
    raise NotImplementedError
