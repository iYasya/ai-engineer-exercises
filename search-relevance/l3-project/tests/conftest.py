"""Fixtures. Tests never need a cluster: they use `FakeSearchEngine`. The `integration` marker
is for tests against a real OpenSearch started with `docker compose up -d`."""

from __future__ import annotations

import pytest

from product_search.engine import FakeSearchEngine, fake_embedding, seeded_catalog
from product_search.service import SearchService


@pytest.fixture
def engine() -> FakeSearchEngine:
    eng = FakeSearchEngine()
    eng.create_index("products-v1", {})
    eng.bulk_index("products-v1", seeded_catalog())
    eng.update_aliases([{"add": {"index": "products-v1", "alias": "products"}}])
    return eng


@pytest.fixture
def service(engine: FakeSearchEngine) -> SearchService:
    return SearchService(engine, fake_embedding)
