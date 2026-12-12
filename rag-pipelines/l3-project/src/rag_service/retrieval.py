"""Online path, retrieval: embed the question, search with the permission filter, rerank."""

from __future__ import annotations

from rag_service.models import Principal, ScoredChunk
from rag_service.protocols import Embedder, Reranker, VectorStore


class Retriever:
    def __init__(
        self,
        embedder: Embedder,
        store: VectorStore,
        reranker: Reranker,
        *,
        top_k: int,
        top_n: int,
        threshold: float,
    ) -> None:
        raise NotImplementedError

    async def retrieve(self, question: str, principal: Principal) -> list[ScoredChunk]:
        """`top_k` candidates from the store (filtered for `principal`), reranked, cut to
        `top_n`, keeping only chunks with reranker score >= `threshold`. An empty result means
        nothing relevant: the caller must refuse. Blank question -> `ValueError`."""
        raise NotImplementedError
