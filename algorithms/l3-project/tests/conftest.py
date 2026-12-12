"""Shared fixtures. `FakeClock` is working test infrastructure for `TokenBucket`."""

from __future__ import annotations

import pytest


class FakeClock:
    """A manual clock: `clock()` returns the current time, `advance(s)` moves it forward."""

    def __init__(self, start: float = 0.0) -> None:
        self.now = start

    def __call__(self) -> float:
        return self.now

    def advance(self, seconds: float) -> None:
        self.now += seconds


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()
