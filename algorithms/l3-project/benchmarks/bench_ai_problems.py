"""Benchmark stub using stdlib `timeit` (no extra dependency).

Why timeit and not pytest-benchmark: the numbers here are for the learner to read and compare
(brute force vs optimised), not to gate CI; timeit adds no dependency and works in a plain script.

Run: `uv run python benchmarks/bench_ai_problems.py` once the problems are implemented.
"""

from __future__ import annotations

import timeit
from collections.abc import Callable


def bench(label: str, fn: Callable[[], object], number: int = 10) -> None:
    """Print the best-of-5 time per call in milliseconds."""
    best = min(timeit.repeat(fn, number=number, repeat=5)) / number
    print(f"{label:<32}{best * 1000:10.3f} ms")


def main() -> None:
    """TODO: benchmark cosine_top_k (1e3/1e4/1e5 vectors, heap vs full sort), LRUCache
    (1e6 get/put mix) and chunk_stream (10 MB of tiny pieces); keep the brute-force version too."""
    raise NotImplementedError


if __name__ == "__main__":
    main()
