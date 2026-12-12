"""Data types shared by every module."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

import numpy as np
from numpy.typing import NDArray

Vector = NDArray[np.float32]
"""A 1-D float32 embedding. Embedders return L2-normalised vectors unless stated otherwise."""

QueryKind = Literal["en", "uk", "photo"]
"""The three query groups of the eval table: English text, Ukrainian text, photo."""

Modality = Literal["image", "caption"]
"""Which representation of a product a ranking comes from."""


@dataclass(frozen=True)
class Product:
    product_id: str
    title: str
    image_bytes: bytes
    """Raw encoded photo (JPEG/PNG), possibly with an EXIF orientation tag."""
    product_type: str = ""
    """ABO `product_type`; the near-duplicate negatives are different products of one type."""


@dataclass(frozen=True)
class Hit:
    product_id: str
    score: float
    """Higher is better. Scores from different modalities are NOT comparable."""


@dataclass(frozen=True)
class SearchConfig:
    """One candidate configuration compared by the eval."""

    name: str
    modalities: tuple[Modality, ...]
    """One entry = a single ranking; several = rank fusion over them."""
    k: int = 10
    rrf_k: int = 60


@dataclass(frozen=True)
class LabelledQuery:
    query_id: str
    text: str | None
    image_bytes: bytes | None
    language: Literal["en", "uk"] | None
    relevant: frozenset[str]
    """Product ids judged relevant. Never empty."""

    @property
    def kind(self) -> QueryKind:
        """ "photo" when `image_bytes` is set, else `language`. `ValueError` for a text query
        without a language or a query with neither text nor image."""
        if self.image_bytes is not None:
            return "photo"
        if self.text is None:
            raise ValueError(f"query {self.query_id} has neither text nor image")
        if self.language is None:
            raise ValueError(f"text query {self.query_id} has no language")
        return self.language


@dataclass(frozen=True)
class LabelledPair:
    """A human label for the near-duplicate threshold."""

    a: str
    b: str
    duplicate: bool


@dataclass
class EvalReport:
    recall_at_10: dict[str, dict[QueryKind, float]] = field(default_factory=dict)
    """`SearchConfig.name` -> query kind -> Recall@10 over the queries of that kind: the columns
    Recall@10 en | Recall@10 uk | Recall@10 photo of the results table."""
    chosen: str | None = None
