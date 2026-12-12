"""Fixtures are real: a deterministic fake embedder, an in-memory store and a tiny catalogue.
Nothing here touches the network, a model download or PostgreSQL."""

from __future__ import annotations

import pytest

from catalog_search.embedding import HashingEmbedder, make_test_image
from catalog_search.models import Product
from catalog_search.store import InMemoryStore


@pytest.fixture
def embedder() -> HashingEmbedder:
    return HashingEmbedder()


@pytest.fixture
def store() -> InMemoryStore:
    return InMemoryStore()


@pytest.fixture
def catalog() -> list[Product]:
    """Twelve products with distinct gradients; p1 is p0 stored rotated with EXIF orientation 6,
    so after `load_image` it shows the same upright picture."""
    items = [
        Product(f"p{i}", f"product {i}", make_test_image(shade=i * 20, orientation=1))
        for i in range(12)
    ]
    items[1] = Product("p1", "product 1 rotated", make_test_image(shade=0, orientation=6))
    return items
