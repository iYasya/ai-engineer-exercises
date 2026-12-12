"""Local persistence: `vectors.npy` plus `meta.json` (model, dimensions, ids, content keys)."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from semantic_search.embedders import Embedder, Vectors
from semantic_search.models import Document, IndexMeta


def content_key(text: str, model: str, dimensions: int) -> str:
    """Hash of `(text, model, dimensions)`; any change to one of them gives a different key."""
    raise NotImplementedError


@dataclass(frozen=True)
class Index:
    meta: IndexMeta
    vectors: Vectors  # row i belongs to meta.doc_ids[i]


def save_index(directory: Path, index: Index) -> None:
    """Write `vectors.npy` and `meta.json`. Creates the directory."""
    raise NotImplementedError


def load_index(directory: Path) -> Index | None:
    """`None` when nothing is stored yet; raises `ValueError` when files disagree on row count."""
    raise NotImplementedError


@dataclass(frozen=True)
class BuildReport:
    computed: int
    reused: int
    removed: int


def build_index(
    directory: Path,
    documents: list[Document],
    embedder: Embedder,
    *,
    batch_size: int = 64,
) -> BuildReport:
    """Bring the stored index in line with `documents`.

    Only documents that are new or whose `content_key` changed are sent to the embedder (via
    `embed_in_batches`, kind `document`); the rest keep their stored vectors. Documents that are no
    longer in the corpus are dropped. Switching to another model or dimensionality changes every
    key, so everything is recomputed. Duplicate ids raise `ValueError`.
    """
    raise NotImplementedError
