"""Indexing: image vectors, VLM captions, caption vectors, near-duplicate clusters."""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from catalog_search.captions import Captioner
from catalog_search.embedding import MultimodalEmbedder, TextEmbedder
from catalog_search.models import Product
from catalog_search.store import VectorStore


@dataclass
class IndexReport:
    indexed: int = 0
    skipped: dict[str, str] = field(default_factory=dict)
    """product_id -> reason (undecodable image, ...). One bad photo never aborts the run."""
    clusters: dict[str, str] = field(default_factory=dict)
    """product_id -> representative product_id of its near-duplicate cluster."""
    captions_generated: int = 0


def index_catalog(
    products: Sequence[Product],
    embedder: MultimodalEmbedder,
    store: VectorStore,
    *,
    caption_embedder: TextEmbedder | None = None,
    captioner: Captioner | None = None,
    dup_threshold: float | None = None,
    batch_size: int = 64,
) -> IndexReport:
    """Indexes `products` into `store`.

    Images go through `preprocess.prepare_image` (the same function queries use), are embedded
    in batches of `batch_size` and stored under modality "image". When `captioner` and
    `caption_embedder` are both given, all captions come from one `captioner.caption_many` run
    (the Message Batches path), and each is embedded and stored under "caption".
    When `dup_threshold` is given, `dedup.cluster_near_duplicates` runs over the image vectors of
    this run and its result goes to `IndexReport.clusters` (representative = smallest id in the
    cluster). Re-running on the
    same products is idempotent. Undecodable images are reported in `skipped`, not raised.
    """
    raise NotImplementedError
