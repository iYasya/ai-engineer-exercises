"""Query DSL builders. Pure functions: easy to test without a cluster."""

from __future__ import annotations

from typing import Any

from product_search.models import Filters, SearchRequest


def filter_clauses(filters: Filters) -> list[dict[str, Any]]:
    """Clauses for `bool.filter` (no scoring): price range, in_stock, brands."""
    raise NotImplementedError


def bool_query(request: SearchRequest) -> dict[str, Any]:
    """BM25 query: `must` match on title and description, `filter` from `filter_clauses`,
    `should` with a boost for `request.boost_brand` (when set)."""
    raise NotImplementedError


def knn_query(vector: list[float], request: SearchRequest, *, k: int = 50) -> dict[str, Any]:
    """k-NN query on `embedding`. Filters must be applied as an efficient filter inside the
    k-NN clause (not as a post-filter that can leave fewer than `size` hits)."""
    raise NotImplementedError


def hybrid_query(vector: list[float], request: SearchRequest) -> dict[str, Any]:
    """`hybrid` query with the BM25 and k-NN sub-queries, in the order the pipeline weights use."""
    raise NotImplementedError


def hybrid_pipeline_body(bm25_weight: float, knn_weight: float) -> dict[str, Any]:
    """Search pipeline body with a `normalization-processor`: `min_max` normalization and
    `arithmetic_mean` combination with the given weights.

    Raises `ValueError` when a weight is negative or the weights do not sum to 1.
    """
    raise NotImplementedError
