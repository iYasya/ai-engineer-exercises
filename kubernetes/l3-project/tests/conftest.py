"""Fixtures. `FakeStreamer` is working test infrastructure; nothing here touches the network,
a cluster or a real model."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator

import pytest
from prometheus_client import CollectorRegistry

from llm_gateway.llm import ProviderUnavailable
from llm_gateway.settings import Settings


class FakeStreamer:
    """Deterministic `TokenStreamer`: yields `tokens` with `delay` seconds between them, or raises
    `ProviderUnavailable` when `fail` is set (simulates a provider outage). `calls` counts every
    `stream()` call, even one whose iterator is never consumed."""

    def __init__(self, tokens: int = 5, delay: float = 0.0) -> None:
        self.tokens = tokens
        self.delay = delay
        self.fail = False
        self.calls = 0

    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        self.calls += 1
        return self._stream()

    async def _stream(self) -> AsyncIterator[str]:
        if self.fail:
            raise ProviderUnavailable("simulated outage")
        for i in range(self.tokens):
            if self.delay:
                await asyncio.sleep(self.delay)
            yield f"tok{i} "


@pytest.fixture
def streamer() -> FakeStreamer:
    return FakeStreamer()


@pytest.fixture
def registry() -> CollectorRegistry:
    """A fresh metrics registry per test, so building several apps never collides."""
    return CollectorRegistry()


@pytest.fixture
def settings(monkeypatch: pytest.MonkeyPatch) -> Settings:
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    return Settings(_env_file=None)
