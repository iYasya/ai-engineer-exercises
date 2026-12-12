"""Fixtures are real: a synthetic support log (no network, no real tokenizer, no Hub)."""

from __future__ import annotations

import pytest

from sft_pipeline.hub import FakeHub
from sft_pipeline.models import Dialogue, Message, RawLog
from sft_pipeline.testing.fake_tokenizer import FakeTokenizer


@pytest.fixture
def tokenizer() -> FakeTokenizer:
    return FakeTokenizer()


@pytest.fixture
def hub() -> FakeHub:
    return FakeHub()


@pytest.fixture
def raw_logs() -> list[RawLog]:
    return [
        RawLog(
            ticket_id=f"t{i}",
            customer_id=f"c{i % 10}",
            turns=[
                ("customer", f"My order {i} has not arrived yet, where is it?"),
                ("agent", f"Order {i} left the warehouse today and arrives in two days."),
            ],
        )
        for i in range(40)
    ]


@pytest.fixture
def dialogues() -> list[Dialogue]:
    return [
        Dialogue(
            id=f"d{i}",
            customer_id=f"c{i % 10}",
            messages=[
                Message(role="user", content=f"Question number {i} about billing."),
                Message(role="assistant", content=f"Answer number {i} about billing."),
            ],
        )
        for i in range(40)
    ]
