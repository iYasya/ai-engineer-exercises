"""One interface over all strategies, selected by `RetrievalConfig`."""

from __future__ import annotations

from retrieval_lab.models import Hit, RetrievalConfig, SearchRequest
from retrieval_lab.ports import ChunkStore, Embedder, Reranker, TextModel


class Retriever:
    def __init__(
        self,
        store: ChunkStore,
        embedder: Embedder,
        config: RetrievalConfig,
        reranker: Reranker | None = None,
        rewriter_model: TextModel | None = None,
    ) -> None:
        """Raises `ValueError` when the config needs a reranker or rewriter model not given."""
        raise NotImplementedError

    async def search(self, request: SearchRequest) -> list[Hit]:
        """Run the configured strategy and return at most `config.top_k` hits, best first.

        - SEMANTIC / KEYWORD: one branch; HYBRID: both branches fused with RRF(`rrf_k`);
          HYBRID_RERANK: hybrid candidates (`candidates`) reordered by the reranker.
        - `request.filters` go to every store call, so tenants never mix.
        - Rewriting runs first; with several queries, each is retrieved and fused with RRF.
        - `config.debug=True` fills `Hit.stages` with the score and rank at every stage the hit
          passed through; otherwise `stages` is empty.
        - Never returns the same `chunk_id` twice.
        """
        raise NotImplementedError
