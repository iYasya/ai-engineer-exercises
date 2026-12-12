"""`clock` and `streamer_factory` are working fakes (see `llm_endpoint.fakes`);
`deploy_dir` points at the deployment files you write."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from pathlib import Path

import pytest

from llm_endpoint.fakes import FakeClock, ScriptedStreamer


@pytest.fixture
def clock() -> FakeClock:
    return FakeClock()


@pytest.fixture
def streamer_factory(clock: FakeClock) -> Callable[..., ScriptedStreamer]:
    """`streamer_factory(chunks=..., ttft_s=..., gap_s=..., fail_after=..., hang_after=...)`."""

    def build(
        chunks: Sequence[str] = ("a", "b", "c"),
        ttft_s: float = 0.2,
        gap_s: float = 0.05,
        fail_after: int | None = None,
        hang_after: int | None = None,
    ) -> ScriptedStreamer:
        return ScriptedStreamer(clock, chunks, ttft_s, gap_s, fail_after, hang_after)

    return build


@pytest.fixture
def deploy_dir() -> Path:
    return Path(__file__).resolve().parent.parent / "deploy"
