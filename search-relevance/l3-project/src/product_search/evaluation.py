"""Relevance evaluation: judgment list, nDCG@10, change log."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path

from pydantic import BaseModel

from product_search.models import Hit


class Judgment(BaseModel):
    """One query with graded relevance (0-3) per product id. Unlisted products count as 0."""

    query: str
    grades: dict[str, int]


class EvalReport(BaseModel):
    label: str
    ndcg_at_10: float
    per_query: dict[str, float]


def load_judgments(path: Path) -> list[Judgment]:
    """Read JSON Lines.

    Raises `ValueError` (with the line number) for bad JSON or a grade outside 0-3.
    """
    raise NotImplementedError


def grade_from_esci_label(label: str) -> int:
    """Map an ESCI `esci_label` to a grade: E -> 3, S -> 2, C -> 1, I -> 0.

    Raises `ValueError` for any other label.
    """
    raise NotImplementedError


def ndcg_at_k(ranked_ids: Sequence[str], grades: dict[str, int], k: int = 10) -> float:
    """nDCG@k with gain `2**grade - 1` and discount `log2(rank + 1)`.

    Returns 0.0 when no product has a positive grade (ideal DCG is 0). Duplicated ids count once.
    """
    raise NotImplementedError


def evaluate(
    label: str,
    search: Callable[[str], list[Hit]],
    judgments: Sequence[Judgment],
) -> EvalReport:
    """Run `search` for each judged query and average nDCG@10 (mean over queries)."""
    raise NotImplementedError


def tune_hybrid_weights(
    run: Callable[[float, float], EvalReport],
    bm25_weights: Sequence[float] = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9),
) -> tuple[float, float, EvalReport]:
    """Grid search for the hybrid pipeline weights on the judgment list.

    `run(bm25_weight, knn_weight)` sets the pipeline up with those weights and returns the
    `evaluate` report; it is called once per `bm25_weight` with `knn_weight = 1 - bm25_weight`.
    Returns the best `(bm25_weight, knn_weight, report)` by nDCG@10; ties go to the first
    candidate. An empty grid or a weight outside [0, 1] raises `ValueError`.
    """
    raise NotImplementedError


def render_change_table(reports: Sequence[EvalReport]) -> str:
    """Markdown table for the README: label, nDCG@10, delta against the previous row."""
    raise NotImplementedError
