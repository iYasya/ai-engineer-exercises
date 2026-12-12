"""Near-duplicate photos: clustering at index time with a tuned threshold."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from catalog_search.models import LabelledPair, Product, Vector


def cluster_near_duplicates(vectors: Mapping[str, Vector], threshold: float) -> dict[str, str]:
    """Maps every product_id to the representative of its cluster (the smallest id in it).

    Two products are in one cluster when connected by pairs with cosine similarity >= `threshold`
    (transitive, e.g. union-find). Singletons map to themselves. Deterministic regardless of
    input order. Vectors are L2-normalised.
    """
    raise NotImplementedError


def tune_threshold(
    vectors: Mapping[str, Vector], pairs: Sequence[LabelledPair]
) -> tuple[float, float]:
    """Picks the threshold that maximises F1 on the labelled `pairs`; returns `(threshold, f1)`.
    Candidates are the observed pair similarities. `ValueError` if the pairs have no positives or
    no negatives, or reference an unknown product id."""
    raise NotImplementedError


def make_duplicate_pairs(
    products: Sequence[Product],
    n_positive: int = 100,
    n_negative: int = 100,
    seed: int = 0,
) -> tuple[list[Product], list[LabelledPair]]:
    """Builds the 200 labelled pairs for `tune_threshold`.

    Positives: `n_positive` products are copied with a re-encode (JPEG quality change), a resize
    or a crop; each copy is a new `Product` with id `"<id>~dup"`, returned as the first element
    (to be indexed next to `products`) and paired with its original as `duplicate=True`.
    Negatives: `n_negative` pairs of two different products with the same `product_type`,
    `duplicate=False`. Seeded, so reruns give the same pairs. `ValueError` if there are not
    enough products or same-type pairs.
    """
    raise NotImplementedError
