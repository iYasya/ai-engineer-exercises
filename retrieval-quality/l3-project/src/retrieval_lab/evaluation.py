"""Run a retriever over the labelled set and compare strategies."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path

from pydantic import BaseModel

from retrieval_lab.models import LabelledQuery, RewriteMode
from retrieval_lab.pipeline import Retriever


class StrategyReport(BaseModel):
    name: str
    recall_at_5: float
    mrr_at_10: float
    ndcg_at_10: float
    p95_latency_ms: float
    per_query_ndcg: dict[str, float]  # for error analysis of the misses


def load_labelled_queries(path: Path) -> list[LabelledQuery]:
    """Read `data/queries.jsonl` (one `LabelledQuery` per line).

    Raises `ValueError` naming the line for malformed rows, duplicate `query_id`s or empty
    `relevant`.
    """
    raise NotImplementedError


async def evaluate(
    name: str, retriever: Retriever, queries: Sequence[LabelledQuery]
) -> StrategyReport:
    """Search each query under its own `tenant_id`, time every call, aggregate the metrics."""
    raise NotImplementedError


def render_markdown(reports: Sequence[StrategyReport]) -> str:
    """A comparison table, one row per strategy, ready to paste into the report."""
    raise NotImplementedError


class RewriteRow(BaseModel):
    mode: str  # "raw", "standalone" or "multi-query"
    recall_at_5: float


async def evaluate_rewrite_modes(
    make_retriever: Callable[[RewriteMode], Retriever], cases: Sequence[LabelledQuery]
) -> list[RewriteRow]:
    """Run task 5's conversational cases (query + history + qrels) once per rewrite mode, in the
    order raw (`RewriteMode.OFF`), standalone, multi-query, and return recall@5 per mode.

    The rewrite mode is part of `RetrievalConfig`, fixed when a `Retriever` is built, so
    `make_retriever(mode)` builds one retriever per mode (same strategy, store and embedder)."""
    raise NotImplementedError


def render_rewrite_table(rows: Sequence[RewriteRow]) -> str:
    """Markdown table `mode | recall@5`, one row per mode."""
    raise NotImplementedError
