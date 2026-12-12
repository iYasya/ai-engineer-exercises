"""Benchmark of the AI-flavoured problems using stdlib `timeit` (no extra dependency).

Why timeit and not pytest-benchmark: the numbers here are for the learner to read and compare
(brute force vs optimised), not to gate CI; timeit adds no dependency and works in a plain script.

Run: `uv run python benchmarks/bench_ai_problems.py` once the problems are implemented, then paste
the printed table into the README.
"""

from __future__ import annotations

import timeit
from collections.abc import Callable
from dataclasses import dataclass


@dataclass(frozen=True)
class BenchRow:
    problem: str  # e.g. "cosine_top_k (heap)", "cosine_top_k (full sort)"
    n: int  # input size
    time_ms: float  # best-of-5 time per call, milliseconds


def bench(problem: str, n: int, fn: Callable[[], object], number: int = 10) -> BenchRow:
    """Best-of-5 `timeit` time per call of `fn`, as a row."""
    best = min(timeit.repeat(fn, number=number, repeat=5)) / number
    return BenchRow(problem, n, best * 1000)


def render_table(rows: list[BenchRow]) -> str:
    """A Markdown table with exactly the columns `problem | n | time_ms`, one row per BenchRow,
    time rounded to 3 decimals. This is the table that goes into the README."""
    raise NotImplementedError


def run_benchmarks() -> list[BenchRow]:
    """TODO: benchmark cosine_top_k (1e3/1e4/1e5 vectors, heap vs full sort), tokenize, LRUCache
    (1e6 get/put mix), TokenBucket (1e6 allow calls) and chunk_stream (10 MB of tiny pieces);
    keep the brute-force version of each too."""
    raise NotImplementedError


def main() -> None:
    print(render_table(run_benchmarks()))


if __name__ == "__main__":
    main()
