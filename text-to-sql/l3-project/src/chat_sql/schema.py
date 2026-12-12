"""Schema description and schema linking. Implement `TableInfo.describe`, `load_schema` and
`SchemaLinker.link`."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import Protocol


@dataclass(frozen=True, slots=True)
class ColumnInfo:
    name: str
    data_type: str
    comment: str | None = None
    samples: tuple[str, ...] = ()  # up to 3 sample values


@dataclass(frozen=True, slots=True)
class TableInfo:
    name: str
    comment: str | None
    columns: tuple[ColumnInfo, ...]
    foreign_keys: tuple[str, ...] = ()  # names of tables this table references

    def describe(self) -> str:
        """Compact prompt text for this table: name, comment, then one line per column with type,
        comment and sample values."""
        raise NotImplementedError


class Embedder(Protocol):
    async def embed(self, texts: Sequence[str]) -> list[list[float]]: ...


class KeywordEmbedder:
    """Deterministic test double: bag-of-words vectors over a fixed vocabulary (already working)."""

    def __init__(self, vocabulary: Sequence[str]) -> None:
        self.vocabulary = [w.lower() for w in vocabulary]

    async def embed(self, texts: Sequence[str]) -> list[list[float]]:
        return [[float(text.lower().count(word)) for word in self.vocabulary] for text in texts]


async def load_schema(dsn: str, schema: str = "public") -> list[TableInfo]:
    """Read tables, columns, `COMMENT ON` text, foreign keys and up to 3 sample values per column
    from `information_schema` / `pg_catalog`. Run it as the read-only role. Sample values of
    columns listed in `PII_COLUMNS` are never read."""
    raise NotImplementedError


PII_COLUMNS: frozenset[str] = frozenset({"email", "phone", "address"})


class SchemaLinker:
    def __init__(self, tables: Sequence[TableInfo], embedder: Embedder, *, top_k: int = 3) -> None:
        self.tables = {t.name: t for t in tables}
        self.embedder = embedder
        self.top_k = top_k

    async def link(self, question: str) -> list[TableInfo]:
        """Return the `top_k` tables closest to the question (cosine similarity between the
        question embedding and each table's `describe()` embedding), plus every table reachable
        through one foreign-key hop from them, in a stable order and without duplicates. Table
        embeddings are computed once and cached. An empty `tables` returns `[]`."""
        raise NotImplementedError
