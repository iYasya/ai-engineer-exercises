from __future__ import annotations

import pytest

from team_gateway.keys import KeyLimits
from team_gateway.limits import InMemoryBucketStore, InMemorySpendStore
from team_gateway.routing import Deployment
from tests.fakes import DictKeyStore, FakeClock, FaultyUpstream, ListAuditSink

ALIAS = "chat-small"

SMALL = KeyLimits(max_budget_usd=1.0, budget_duration_s=86_400, rpm_limit=5, tpm_limit=1_000)
LARGE = KeyLimits(max_budget_usd=50.0, budget_duration_s=86_400, rpm_limit=100, tpm_limit=100_000)


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def key_store() -> DictKeyStore:
    return DictKeyStore()


@pytest.fixture
def bucket_store() -> InMemoryBucketStore:
    """Shared by every replica built in a test: this is what makes limits global."""
    return InMemoryBucketStore()


@pytest.fixture
def spend_store() -> InMemorySpendStore:
    """Shared by every replica built in a test, like `bucket_store`."""
    return InMemorySpendStore()


@pytest.fixture
def audit() -> ListAuditSink:
    return ListAuditSink()


@pytest.fixture
def upstream(clock: FakeClock) -> FaultyUpstream:
    return FaultyUpstream(clock)


@pytest.fixture
def deployments() -> list[Deployment]:
    """Two deployments of one alias, e.g. two regions."""
    return [
        Deployment("eu", ALIAS, "model-x", "https://eu.example.invalid", "KEY_EU"),
        Deployment("us", ALIAS, "model-x", "https://us.example.invalid", "KEY_US"),
    ]
