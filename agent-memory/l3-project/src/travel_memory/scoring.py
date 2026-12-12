"""Retrieval scoring: similarity, recency and importance combined."""

from __future__ import annotations

from collections.abc import Sequence
from datetime import datetime

from travel_memory.models import Memory, ScoredMemory


def cosine(a: Sequence[float], b: Sequence[float]) -> float:
    """Cosine similarity; 0.0 if either vector is all zeros. Raises `ValueError` on a length
    mismatch."""
    raise NotImplementedError


def recency(updated_at: datetime, now: datetime, half_life_days: float = 30.0) -> float:
    """Exponential decay in (0, 1]: 1.0 at `now`, 0.5 after one half-life."""
    raise NotImplementedError


def combine(
    similarity: float,
    recency_score: float,
    importance: float,
    weights: tuple[float, float, float] = (1.0, 1.0, 1.0),
) -> float:
    """Weighted sum of the three signals, in the order similarity, recency, importance."""
    raise NotImplementedError


def rank(scored: Sequence[ScoredMemory], limit: int) -> list[ScoredMemory]:
    """Highest `score` first, at most `limit` items; ties are broken by newer `updated_at`."""
    raise NotImplementedError


def score_memory(memory: Memory, similarity: float, now: datetime) -> ScoredMemory:
    """Build a `ScoredMemory` from one record using `recency` and `combine`."""
    raise NotImplementedError
