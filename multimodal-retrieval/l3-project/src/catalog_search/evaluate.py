"""Eval on labelled queries, latency percentiles, config selection."""

from __future__ import annotations

from collections.abc import Callable, Sequence

from catalog_search.models import EvalReport, Hit, LabelledQuery, QueryKind, SearchConfig


def recall_at_k(ranked_ids: Sequence[str], relevant: frozenset[str], k: int = 10) -> float:
    """|relevant found in the top k| / |relevant|. `ValueError` if `relevant` is empty."""
    raise NotImplementedError


def evaluate_configs(
    queries: Sequence[LabelledQuery],
    configs: Sequence[SearchConfig],
    run: Callable[[LabelledQuery, SearchConfig], list[Hit]],
) -> EvalReport:
    """Mean Recall@10 per config, split by `LabelledQuery.kind` (en, uk, photo; `run` dispatches
    text and photo queries). Fills `EvalReport.recall_at_10` (config -> kind -> recall) and
    `chosen` (see `choose_config`). A kind with no queries is left out of that config's dict."""
    raise NotImplementedError


def choose_config(recall_at_10: dict[str, dict[QueryKind, float]], tolerance: float = 0.0) -> str:
    """The config with the highest mean Recall@10 over its kinds (en, uk, photo); with a
    `tolerance`, the simplest (fewest modalities / cheapest) one within it is up to you to define
    and document. Ties are broken deterministically. `ValueError` on an empty dict."""
    raise NotImplementedError


def render_results_table(report: EvalReport) -> str:
    """Markdown table `configuration | Recall@10 en | Recall@10 uk | Recall@10 photo`, one row
    per config (image embeddings, VLM-caption embeddings, RRF fusion), the chosen one marked."""
    raise NotImplementedError


def pool_candidates(
    queries: Sequence[LabelledQuery],
    configs: Sequence[SearchConfig],
    run: Callable[[LabelledQuery, SearchConfig], list[Hit]],
    depth: int = 20,
) -> dict[str, list[str]]:
    """Relevance-label pool for the text queries: query_id -> the union of the top-`depth`
    product ids of every configuration (deduplicated, deterministic order). Photo queries are
    skipped: their relevant item is the listing of the source photo."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Nearest-rank percentile, `q` in (0, 100]. `ValueError` on empty input or bad `q`."""
    raise NotImplementedError


def measure_latency_ms(call: Callable[[], object], runs: int) -> list[float]:
    """Wall-clock milliseconds of `runs` calls (after one warm-up), for p95 via `percentile`."""
    raise NotImplementedError
