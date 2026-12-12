"""Working test infrastructure: a fake clock and a scripted streamer. Not part of your work."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Sequence


class FakeClock:
    """A clock that moves only when told to."""

    def __init__(self, start: float = 0.0) -> None:
        self.t = start

    def __call__(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


class ScriptedStreamer:
    """Streams `chunks`; advances `clock` by `ttft_s` before the first chunk and by `gap_s`
    before each later one. If `fail_after` is set, raises `RuntimeError` after that many chunks.
    If `hang_after` is set, blocks forever (until cancelled) after that many chunks, so a real
    `asyncio` timeout fires.

    Each chunk is preceded by `await asyncio.sleep(0)`, so concurrent streams interleave.
    `prompts` records every prompt received; `in_flight` / `max_in_flight` count open streams
    (a stream is open from its first step until it finishes, fails or is cancelled).
    """

    def __init__(
        self,
        clock: FakeClock,
        chunks: Sequence[str] = ("a", "b", "c"),
        ttft_s: float = 0.2,
        gap_s: float = 0.05,
        fail_after: int | None = None,
        hang_after: int | None = None,
    ) -> None:
        self.clock = clock
        self.chunks = list(chunks)
        self.ttft_s = ttft_s
        self.gap_s = gap_s
        self.fail_after = fail_after
        self.hang_after = hang_after
        self.prompts: list[str] = []
        self.in_flight = 0
        self.max_in_flight = 0

    async def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        self.prompts.append(prompt)
        self.in_flight += 1
        self.max_in_flight = max(self.max_in_flight, self.in_flight)
        try:
            for i, chunk in enumerate(self.chunks[:max_tokens]):
                await asyncio.sleep(0)
                if self.fail_after is not None and i == self.fail_after:
                    raise RuntimeError("stream broke")
                if self.hang_after is not None and i == self.hang_after:
                    await asyncio.Event().wait()
                self.clock.advance(self.ttft_s if i == 0 else self.gap_s)
                yield chunk
        finally:
            self.in_flight -= 1
