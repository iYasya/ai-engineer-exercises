"""Index settings and mapping: custom analyzers, synonyms, multi-fields, knn_vector."""

from __future__ import annotations

from typing import Any


def index_body(*, dim: int, synonyms_path: str = "synonyms/synonyms.txt") -> dict[str, Any]:
    """Return the full `PUT /<index>` body (`settings` + `mappings`).

    Settings: an index-time analyzer (lowercase, asciifolding, stemmer) and a separate search-time
    analyzer ending in an `updateable: true` `synonym_graph` filter that reads `synonyms_path`
    (so synonyms can be refreshed without reindex; they must NOT be applied at index time).
    `index.knn` must be enabled.
    Mappings: `title` text + `title.keyword` multi-field, `description` text, `brand` keyword,
    `price` float, `in_stock` boolean, `embedding` knn_vector of `dim` dimensions.
    """
    raise NotImplementedError
