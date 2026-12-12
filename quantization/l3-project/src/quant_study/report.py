"""The study table and the recommendation."""

from __future__ import annotations

from collections.abc import Sequence

from quant_study.models import PerformanceRow, QualityRow, Recommendation


def render_markdown(performance: Sequence[PerformanceRow], quality: Sequence[QualityRow]) -> str:
    """Markdown report: one table with the columns `variant, weights GB, max concurrency,
    output tokens/s, p50 latency` plus overall quality and perplexity per variant, then a
    per-segment quality table. Variants appear in the input order; both inputs must cover the
    same variants, else `ValueError`."""
    raise NotImplementedError


def recommend(
    performance: Sequence[PerformanceRow],
    quality: Sequence[QualityRow],
    threshold: float,
) -> Recommendation:
    """Pick the best variant whose accuracy drop vs the baseline (first row) is at most
    `threshold` (absolute, 0.02 = 2 pp, the documented default) in every segment
    (ag_news class). "Best" is the highest throughput; ties go to lower memory.
    If only the baseline qualifies, recommend it and say so in `rationale`.
    Raises `ValueError` on an empty or mismatched input."""
    raise NotImplementedError
