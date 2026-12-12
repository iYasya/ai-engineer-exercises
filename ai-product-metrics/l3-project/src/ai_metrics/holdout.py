"""Naive (opt-in) vs holdout comparison of AI impact."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass


@dataclass(frozen=True)
class GroupStats:
    users: int
    tasks: int
    completion_rate: float | None
    median_duration_seconds: float | None


@dataclass(frozen=True)
class AiImpact:
    """Difference with AI minus without AI, both groups described."""

    with_ai: GroupStats
    without_ai: GroupStats
    completion_rate_diff: float | None
    median_duration_diff_seconds: float | None


def naive_comparison(conn: sqlite3.Connection, *, feature: str) -> AiImpact:
    """Compare users who used AI (opted in) with users who did not. Biased by self-selection."""
    raise NotImplementedError


def holdout_comparison(conn: sqlite3.Connection, *, feature: str) -> AiImpact:
    """Compare eligible users who got the feature with the holdout (`in_holdout = 1`) group.

    Raises ValueError when the holdout is empty: without it the comparison is not causal.
    """
    raise NotImplementedError
