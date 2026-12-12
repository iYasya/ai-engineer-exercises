"""Eval on labelled queries, latency percentiles, config selection."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from catalog_search.models import EvalReport, Hit, LabelledQuery, SearchConfig


def recall_at_k(ranked_ids: Sequence[str], relevant: frozenset[str], k: int = 10) -> float:
    """|relevant found in the top k| / |relevant|. `ValueError` if `relevant` is empty."""
    raise NotImplementedError


def evaluate_configs(
    queries: Sequence[LabelledQuery],
    configs: Sequence[SearchConfig],
    run: Callable[[LabelledQuery, SearchConfig], list[Hit]],
) -> EvalReport:
    """Mean Recall@10 per config over `queries` (text and photo queries alike; `run` dispatches).
    Fills `EvalReport.recall_at_10` and `chosen` (see `choose_config`)."""
    raise NotImplementedError


def choose_config(recall_at_10: dict[str, float], tolerance: float = 0.0) -> str:
    """The config with the highest Recall@10; with a `tolerance`, the simplest (fewest
    modalities / cheapest) one within it is up to you to define and document. Ties are broken
    deterministically. `ValueError` on an empty dict."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Nearest-rank percentile, `q` in (0, 100]. `ValueError` on empty input or bad `q`."""
    raise NotImplementedError


def measure_latency_ms(call: Callable[[], object], runs: int) -> list[float]:
    """Wall-clock milliseconds of `runs` calls (after one warm-up), for p95 via `percentile`."""
    raise NotImplementedError
