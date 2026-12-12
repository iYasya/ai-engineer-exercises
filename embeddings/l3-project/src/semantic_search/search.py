"""One search interface for keyword (BM25) and semantic search."""

from __future__ import annotations

from typing import Protocol

from semantic_search.embedders import Embedder
from semantic_search.models import Document, SearchHit
from semantic_search.store import Index


class ModelMismatchError(Exception):
    """The query embedder is not the model (or dimensionality) the index was built with."""


class Searcher(Protocol):
    def search(self, query: str, k: int = 5) -> list[SearchHit]:
        """Best `k` documents for `query`, best first, ranks 1..k."""
        ...


class SemanticSearcher:
    def __init__(self, index: Index, embedder: Embedder) -> None:
        """Raises `ModelMismatchError` if `embedder.name` or `.dimensions` differ from
        `index.meta` (reject at construction, before any query is encoded)."""
        raise NotImplementedError

    def search(self, query: str, k: int = 5) -> list[SearchHit]:
        """Encode with kind `query`, score with `cosine_similarity`, pick with `top_k`."""
        raise NotImplementedError


class Bm25Searcher:
    def __init__(self, documents: list[Document]) -> None:
        """Build a `rank_bm25.BM25Okapi` over a tokenizer of your choice (document the choice)."""
        raise NotImplementedError

    def search(self, query: str, k: int = 5) -> list[SearchHit]:
        raise NotImplementedError
