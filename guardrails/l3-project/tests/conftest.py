"""Fakes: `FakeRail` returns a scripted score after a delay (or hangs / raises), `fake_generate`
makes a cancellable generation, `RecordingLog` keeps decisions. No network, no real sleeps beyond
tiny `asyncio.sleep` delays."""

from __future__ import annotations

import asyncio

import pytest

from guardrail_layer.models import Decision, Direction, RailScore


class FakeRail:
    def __init__(
        self,
        name: str,
        direction: Direction = Direction.INPUT,
        *,
        scores: dict[str, float] | None = None,
        default: float = 0.0,
        delay_s: float = 0.0,
        hang: bool = False,
        error: Exception | None = None,
    ) -> None:
        """`scores` maps exact text -> score, else `default`. `hang` never returns (timeout
        tests); `error` is raised after the delay."""
        self.name = name
        self.direction = direction
        self.scores = scores or {}
        self.default = default
        self.delay_s = delay_s
        self.hang = hang
        self.error = error
        self.calls = 0

    async def score(self, text: str) -> RailScore:
        self.calls += 1
        if self.hang:
            await asyncio.Event().wait()
        if self.delay_s:
            await asyncio.sleep(self.delay_s)
        if self.error is not None:
            raise self.error
        return RailScore(score=self.scores.get(text, self.default))


class FakeGenerate:
    """Generation that takes `delay_s`, records start / completion / cancellation."""

    def __init__(self, reply: str = "ok", delay_s: float = 0.0) -> None:
        self.reply = reply
        self.delay_s = delay_s
        self.started = 0
        self.completed = 0
        self.cancelled = 0

    async def __call__(self, prompt: str) -> str:
        self.started += 1
        try:
            await asyncio.sleep(self.delay_s)
        except asyncio.CancelledError:
            self.cancelled += 1
            raise
        self.completed += 1
        return self.reply


class RecordingLog:
    def __init__(self) -> None:
        self.decisions: list[Decision] = []

    def record(self, decision: Decision) -> None:
        self.decisions.append(decision)


@pytest.fixture
def log() -> RecordingLog:
    return RecordingLog()


@pytest.fixture
def generate() -> FakeGenerate:
    return FakeGenerate()
