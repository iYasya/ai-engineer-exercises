from __future__ import annotations

import pytest

from knowledge_assistant.routing import RoutingConfig
from knowledge_assistant.tenancy import TenantContext
from tests.fakes import (
    ENTERPRISE,
    FREE,
    CollectingSink,
    DictDirectory,
    FakeClock,
    HashEmbedder,
    InMemoryQueue,
    InMemoryQuotaStore,
    InMemoryVectorStore,
)


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def quota_store(clock: FakeClock) -> InMemoryQuotaStore:
    return InMemoryQuotaStore(clock)


@pytest.fixture
def queue() -> InMemoryQueue:
    return InMemoryQueue()


@pytest.fixture
def store() -> InMemoryVectorStore:
    return InMemoryVectorStore()


@pytest.fixture
def embedder() -> HashEmbedder:
    return HashEmbedder()


@pytest.fixture
def sink() -> CollectingSink:
    return CollectingSink()


@pytest.fixture
def directory() -> DictDirectory:
    return DictDirectory(
        {"acme": ENTERPRISE, "tiny": FREE}, api_keys={"key-acme": "acme", "key-tiny": "tiny"}
    )


@pytest.fixture
def routing() -> RoutingConfig:
    return RoutingConfig(small_model="small", large_model="large", fallback_models=("backup",))


@pytest.fixture
def acme() -> TenantContext:
    return TenantContext("acme", ENTERPRISE, "req-acme")


@pytest.fixture
def tiny() -> TenantContext:
    return TenantContext("tiny", FREE, "req-tiny")
