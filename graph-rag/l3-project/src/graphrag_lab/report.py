"""Step 7: latency and cost per mode. The written conclusion is a deliverable, not code."""

from __future__ import annotations

from dataclasses import dataclass

from graphrag_lab.evals import QuestionKind
from graphrag_lab.models import RetrievalMode, Usage


@dataclass(frozen=True, slots=True)
class Pricing:
    """USD per million tokens; take real numbers from the provider's price list."""

    input_per_mtok: float
    output_per_mtok: float


def cost_usd(usage: Usage, pricing: Pricing) -> float:
    raise NotImplementedError


def percentile(values: list[float], p: float) -> float:
    """Nearest-rank percentile, `0 < p <= 100`. Raises `ValueError` on empty input or bad `p`."""
    raise NotImplementedError


def latency_summary(
    samples: dict[RetrievalMode, list[float]],
) -> dict[RetrievalMode, tuple[float, float]]:
    """(p50, p95) seconds per mode."""
    raise NotImplementedError


def render_report(
    accuracy: dict[tuple[RetrievalMode, QuestionKind], float],
    latency: dict[RetrievalMode, tuple[float, float]],
    index_usage: Usage,
    index_cost: float,
    update_usage: Usage,
    update_cost: float,
) -> str:
    """Markdown: the table mode | question type | share correct, the table mode | p50 latency |
    p95 latency, and the cost of indexing the whole corpus and of updating one document, each in
    $ and tokens (input and output from the `Usage`)."""
    raise NotImplementedError
