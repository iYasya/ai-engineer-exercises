"""Tests never call the model. `scripted_client(replies)` returns an autospecced
`AsyncAnthropic` whose `messages.create` is an `AsyncMock` returning the replies in order
(an `Exception` in the list is raised instead). Build replies with `reply(...)`. `FakeClock`
gives deterministic time; `PRICES` is a test price table (round numbers, not real prices)."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from unittest.mock import AsyncMock, MagicMock, create_autospec

import pytest
from anthropic import AsyncAnthropic
from anthropic.resources.messages import AsyncMessages
from anthropic.types import Message, TextBlock, Usage

from cost_latency.models import ModelConfig
from cost_latency.pricing import ModelPrice, PriceTable

PRICES = PriceTable(
    prices={
        # Anthropic list prices (prompts up to 100K tokens for Haiku 5.5); 5-minute cache
        # writes are 1.25x input; cache reads are 0.1x (Haiku 5.5) and $0.20 (Opus 5.5).
        "claude-haiku-5-5": ModelPrice(
            input_per_mtok=0.1,
            output_per_mtok=0.5,
            cache_write_per_mtok=0.125,
            cache_read_per_mtok=0.01,
        ),
        "claude-opus-5-5": ModelPrice(
            input_per_mtok=4.0,
            output_per_mtok=20.0,
            cache_write_per_mtok=5.0,
            cache_read_per_mtok=0.2,
        ),
    }
)


def reply(
    text: str,
    *,
    model: str = "claude-haiku-5-5",
    input_tokens: int = 100,
    output_tokens: int = 20,
    cache_creation: int = 0,
    cache_read: int = 0,
) -> Message:
    return Message(
        id="msg_test",
        type="message",
        role="assistant",
        model=model,
        content=[TextBlock(type="text", text=text)],
        stop_reason="end_turn",
        usage=Usage(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_creation_input_tokens=cache_creation,
            cache_read_input_tokens=cache_read,
        ),
    )


class FakeClock:
    """Manual clock: `clock()` returns the current time, `advance(s)` moves it."""

    def __init__(self, start: float = 1_000.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


@pytest.fixture
def scripted_client() -> Callable[[Sequence[Message | Exception]], MagicMock]:
    def build(replies: Sequence[Message | Exception]) -> MagicMock:
        client: MagicMock = create_autospec(AsyncAnthropic, instance=True)
        client.messages = create_autospec(AsyncMessages, instance=True)
        client.messages.create = AsyncMock(side_effect=list(replies))
        return client

    return build


@pytest.fixture
def prices() -> PriceTable:
    return PRICES


@pytest.fixture
def models() -> ModelConfig:
    return ModelConfig()


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()
