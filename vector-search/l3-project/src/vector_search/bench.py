"""Benchmark: recall@10 against exact search and p95 latency per index configuration."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class IndexConfig:
    """One index variant to build and measure, e.g. HNSW m=16/ef_construction=64."""

    name: str
    kind: Literal["hnsw", "ivfflat"]
    build_params: dict[str, int]
    """`{"m": 16, "ef_construction": 64}` or `{"lists": 100}`."""
    query_params: dict[str, int]
    """`{"hnsw.ef_search": 100}` or `{"ivfflat.probes": 10}`, applied with `SET` per run."""


@dataclass(frozen=True)
class BenchResult:
    config: str
    recall_at_10: float
    p95_ms: float
    build_seconds: float
    index_bytes: int


def recall_at_k(
    exact: Sequence[Sequence[str]], approx: Sequence[Sequence[str]], k: int = 10
) -> float:
    """Mean over queries of |exact[:k] & approx[:k]| / k.

    Both inputs hold one id list per query, in the same query order. Raises `ValueError` when the
    lengths differ or there are no queries.
    """
    raise NotImplementedError


def p95(latencies_ms: Sequence[float]) -> float:
    """95th percentile (nearest-rank). Raises `ValueError` on an empty sequence."""
    raise NotImplementedError


def default_configs() -> list[IndexConfig]:
    """At least three configurations, e.g. HNSW at two `ef_search` values and one IVFFlat."""
    raise NotImplementedError


def run_benchmark(
    dsn: str,
    configs: Sequence[IndexConfig],
    *,
    n_vectors: int = 100_000,
    n_queries: int = 200,
    seed: int = 0,
) -> list[BenchResult]:
    """Load `n_vectors` seeded random vectors (>= 100k), compute the exact top-10 once, then for
    every config build the index, run the queries and fill a `BenchResult`. Drops each index
    before building the next one so the results are independent."""
    raise NotImplementedError


def render_report(results: Sequence[BenchResult]) -> str:
    """Markdown table, one row per config, sorted by recall descending."""
    raise NotImplementedError


def main() -> None:
    """CLI entry point: reads `VECTOR_SEARCH_DSN`, runs `default_configs`, prints the report."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
