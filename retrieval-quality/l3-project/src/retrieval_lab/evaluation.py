"""Run a retriever over the labelled set and compare strategies."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel

from retrieval_lab.models import LabelledQuery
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
