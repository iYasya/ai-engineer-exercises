"""The search service: one entry point for BM25, k-NN and hybrid."""

from __future__ import annotations

from product_search.engine import Embedder, SearchEngine
from product_search.models import Hit, SearchRequest

PIPELINE_NAME = "hybrid-pipeline"


class SearchService:
    def __init__(
        self,
        engine: SearchEngine,
        embed: Embedder,
        *,
        alias: str = "products",
        bm25_weight: float = 0.3,
        knn_weight: float = 0.7,
    ) -> None:
        self.engine = engine
        self.embed = embed
        self.alias = alias
        self.bm25_weight = bm25_weight
        self.knn_weight = knn_weight

    def setup_pipeline(self) -> None:
        """Create or replace the hybrid search pipeline from the current weights."""
        raise NotImplementedError

    def search(self, request: SearchRequest) -> list[Hit]:
        """Search the alias in `request.mode`.

        Empty/blank query raises `ValueError`. Only HYBRID passes `PIPELINE_NAME`. Hits are
        sorted by descending score and truncated to `request.size`. Filters never change scores.
        """
        raise NotImplementedError
