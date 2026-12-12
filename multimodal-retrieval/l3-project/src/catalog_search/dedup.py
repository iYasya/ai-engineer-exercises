"""Near-duplicate photos: clustering at index time with a tuned threshold."""

from __future__ import annotations

from collections.abc import Mapping, Sequence

from catalog_search.models import LabelledPair, Vector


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
