"""The real `SearchEngine` over opensearch-py. Used by `integration` tests and the CLI only."""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from opensearchpy import OpenSearch

from product_search.models import Hit, Product


class OpenSearchEngine:
    """Implements `SearchEngine` against a real cluster.

    Contract notes: `bulk_index` refreshes before returning; `update_aliases` sends one
    `_aliases` request; connection errors propagate (the caller decides about retries).
    """

    def __init__(self, client: OpenSearch) -> None:
        self.client = client

    def create_index(self, name: str, body: dict[str, Any]) -> None:
        raise NotImplementedError

    def bulk_index(self, index: str, products: Sequence[Product]) -> None:
        raise NotImplementedError

    def search(
        self, target: str, body: dict[str, Any], *, pipeline: str | None = None
    ) -> list[Hit]:
        raise NotImplementedError

    def put_search_pipeline(self, name: str, body: dict[str, Any]) -> None:
        raise NotImplementedError

    def reindex(self, source: str, dest: str) -> None:
        raise NotImplementedError

    def count(self, index: str) -> int:
        raise NotImplementedError

    def update_aliases(self, actions: list[dict[str, Any]]) -> None:
        raise NotImplementedError

    def refresh_search_analyzers(self, index: str) -> None:
        raise NotImplementedError

    def resolve_alias(self, alias: str) -> list[str]:
        raise NotImplementedError
