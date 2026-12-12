"""Amazon Berkeley Objects (ABO, CC BY 4.0 per the bucket README) as the catalogue.

Data: https://amazon-berkeley-objects.s3.amazonaws.com/index.html (listing metadata JSON plus
catalogue images). Downloads are network: never in the default test run, `live` tests only.
"""

from __future__ import annotations

from pathlib import Path

from catalog_search.models import Product


def load_abo_listings(path: Path, n: int = 10_000) -> list[Product]:
    """Reads `n` listings from a local copy of the ABO metadata and images at `path`.

    Each `Product` has the listing's main image bytes, its English title (`en_*` entry of the
    multilingual `item_name`) and its `product_type`. Skips listings without a main image or an
    English title; deterministic order (sorted by item id) so reruns pick the same `n`.
    `ValueError` if fewer than `n` usable listings exist. Does not download anything.
    """
    raise NotImplementedError


def load_alternate_image(path: Path, product_id: str) -> bytes:
    """Another catalogue image of the same listing (not its main image), for a photo query.
    `LookupError` if the listing has only one image."""
    raise NotImplementedError
