"""Fixtures. Tests never call a real model or database: the provider is `RecordingProvider`,
detection in gateway tests is `LabelFileDetector`, stores are the in-memory fakes."""

from __future__ import annotations

from datetime import UTC, datetime

import pytest

from pii_gateway.detection import LabelFileDetector
from pii_gateway.leakscan import RecordingTracer
from pii_gateway.models import LabelledTicket, PiiSpan, PiiType, Ticket
from pii_gateway.provider import RecordingProvider
from pii_gateway.stores import InMemoryAuditLog, InMemoryConversations, InMemoryUserStore

NOW = datetime(2026, 6, 15, tzinfo=UTC)

_TEXT = "Hi, I am Anna Kowalska (anna@example.com), customer CUST-004217. Please call me."


def _span(text: str, value: str, type_: PiiType) -> PiiSpan:
    start = text.index(value)
    return PiiSpan(start, start + len(value), type_)


@pytest.fixture
def labelled() -> list[LabelledTicket]:
    ticket = Ticket("t1", "u1", _TEXT)
    spans = (
        _span(_TEXT, "Anna Kowalska", PiiType.PERSON),
        _span(_TEXT, "anna@example.com", PiiType.EMAIL),
        _span(_TEXT, "CUST-004217", PiiType.CUSTOMER_ID),
    )
    return [LabelledTicket(ticket, spans)]


@pytest.fixture
def detector(labelled: list[LabelledTicket]) -> LabelFileDetector:
    return LabelFileDetector(labelled)


@pytest.fixture
def provider() -> RecordingProvider:
    return RecordingProvider()


@pytest.fixture
def tracer() -> RecordingTracer:
    return RecordingTracer()


@pytest.fixture
def conversations() -> InMemoryConversations:
    return InMemoryConversations()


@pytest.fixture
def vectors() -> InMemoryUserStore:
    return InMemoryUserStore()


@pytest.fixture
def cache() -> InMemoryUserStore:
    return InMemoryUserStore()


@pytest.fixture
def provider_storage() -> InMemoryUserStore:
    return InMemoryUserStore()


@pytest.fixture
def audit() -> InMemoryAuditLog:
    return InMemoryAuditLog()
