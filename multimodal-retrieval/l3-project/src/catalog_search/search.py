"""Query side: text or photo in, ranked products out, rank fusion across modalities."""

from __future__ import annotations

from collections.abc import Sequence

from catalog_search.captions import Captioner
from catalog_search.embedding import MultimodalEmbedder, TextEmbedder
from catalog_search.models import Hit, SearchConfig
from catalog_search.store import VectorStore


def rrf_fuse(rankings: Sequence[Sequence[Hit]], k: int = 60, top: int = 10) -> list[Hit]:
    """Reciprocal rank fusion: score(d) = sum over rankings of 1 / (k + rank), rank starting at 1.

    Uses ranks only, never the raw scores (cosines of different modalities are not comparable,
    that is the modality gap). Ties break by product_id for determinism. Returns at most `top`
    hits with the fused score. Empty input gives an empty list; `k` must be positive
    (`ValueError` otherwise).
    """
    raise NotImplementedError


class CatalogSearcher:
    def __init__(
        self,
        embedder: MultimodalEmbedder,
        store: VectorStore,
        caption_embedder: TextEmbedder | None = None,
        captioner: Captioner | None = None,
    ) -> None:
        self.embedder = embedder
        self.store = store
        self.caption_embedder = caption_embedder
        self.captioner = captioner

    def search_text(self, text: str, config: SearchConfig) -> list[Hit]:
        """Ukrainian or English text. Per modality in `config.modalities`: "image" embeds the
        text with the CLIP text tower and searches the image table; "caption" embeds it with
        `caption_embedder` and searches the caption table. Several modalities are fused with
        `rrf_fuse`. `ValueError` for blank text or a "caption" config without `caption_embedder`."""
        raise NotImplementedError

    def search_image(self, image_bytes: bytes, config: SearchConfig) -> list[Hit]:
        """A photo query: preprocessed by `preprocess.prepare_image`, embedded, searched in the
        "image" table. A photo has no caption-space vector, so for configs with "caption" either
        caption the query photo with `captioner` and search the caption table with
        `caption_embedder`, or raise `ValueError`; a "caption" config without both always raises.
        Document your choice."""
        raise NotImplementedError
