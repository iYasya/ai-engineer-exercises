"""Retrieval metrics and the comparison report."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from semantic_search.models import LabelledQuery
from semantic_search.search import Searcher


def hit_rate_at_k(ranked_ids: list[str], relevant: frozenset[str], k: int) -> float:
    """1.0 if any relevant id is in the first `k` of `ranked_ids`, else 0.0."""
    raise NotImplementedError


def reciprocal_rank(ranked_ids: list[str], relevant: frozenset[str]) -> float:
    """`1 / rank` of the first relevant id; 0.0 when none is retrieved."""
    raise NotImplementedError


@dataclass(frozen=True)
class SystemResult:
    name: str
    hit_rate_at_5: float
    mrr: float
    mean_latency_ms: float
    price_usd: float  # embedding cost of the corpus plus the queries; 0 for BM25 and local models


def evaluate(
    name: str, searcher: Searcher, queries: list[LabelledQuery], *, price_usd: float
) -> SystemResult:
    """Run every query (k=10), average hit rate@5 and MRR, time each `search` call.

    `price_usd` is an explicit input: compute it from the provider's current price list and the
    tokens you embedded (0 only for BM25 and local models).

    Fewer than 1 query raises `ValueError`.
    """
    raise NotImplementedError


def winners(queries: list[LabelledQuery], systems: Mapping[str, Searcher]) -> dict[str, list[str]]:
    """For each system name, the queries it answers in the top 5 while at least one other
    system does not. Used to pick the examples for the report."""
    raise NotImplementedError


def render_report(results: list[SystemResult], examples: dict[str, list[str]]) -> str:
    """Markdown table (hit rate@5, MRR, latency, price) plus the winner examples."""
    raise NotImplementedError
