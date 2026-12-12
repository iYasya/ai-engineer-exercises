"""Benchmark: recall@10 against exact search and p95 latency per index configuration, on the
100k vectors of `Qdrant/dbpedia-entities-openai3-text-embedding-3-large-1536-100K`."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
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


@dataclass(frozen=True)
class Dataset:
    """The benchmark data: vectors with the synthetic metadata the service filters on."""

    ids: list[str]
    vectors: Sequence[Sequence[float]]
    """1536-dim rows of the dbpedia table."""
    tenant_ids: list[str]
    doc_types: list[str]
    query_indices: list[int]
    """Rows used as queries (200); each is excluded from its own result list."""


def load_dataset(parquet_path: Path, *, n_vectors: int = 100_000, seed: int = 0) -> Dataset:
    """Read the first `n_vectors` rows of the dbpedia parquet (`pyarrow`, `bench` extra, imported
    lazily), pick 200 random rows as queries (seeded) and assign tenant and document type with
    `assign_tenants_and_doc_types`. Does not download: `parquet_path` is a file you fetched.
    `ValueError` if the file has fewer than `n_vectors` rows or a vector is not 1536-dim."""
    raise NotImplementedError


def assign_tenants_and_doc_types(
    n: int, *, seed: int = 0, small_tenant_share: float = 0.01
) -> tuple[list[str], list[str]]:
    """Synthetic `tenant_id` and `doc_type` per row, as in task 5: one tenant holds
    `1 - small_tenant_share` of the rows (99%), another the rest (1%); `doc_type` has at least
    two values. Seeded, so reruns give the same split."""
    raise NotImplementedError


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
    parquet_path: Path,
    n_vectors: int = 100_000,
    seed: int = 0,
) -> list[BenchResult]:
    """Load the dbpedia dataset (`load_dataset`, all 100k vectors with the skewed `tenant_id`),
    compute the exact top-10 of its 200 query vectors once (each query excluded from its own
    result), then for every config build the index, run the queries and fill a `BenchResult`.
    Drops each index before building the next one so the results are independent."""
    raise NotImplementedError


def render_report(results: Sequence[BenchResult]) -> str:
    """Markdown table `config | recall@10 against exact search | p95 latency, ms`, one row per
    config, sorted by recall descending."""
    raise NotImplementedError


def main() -> None:
    """CLI entry point: reads `VECTOR_SEARCH_DSN` and the parquet path argument, runs
    `default_configs`, prints the report."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
