"""Working test infrastructure: a deterministic provider, STT and store, and a controllable clock.

`FakeTtsProvider` "encodes" text as UTF-8 bytes split into fixed-size chunks, so `FakeStt` can
decode it back. That makes the STT round trip testable without audio models.
"""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator

from reply_narration.models import VoiceSettings
from reply_narration.providers import ProviderError


class FakeClock:
    def __init__(self, start: float = 0.0) -> None:
        self.t = start

    def now(self) -> float:
        return self.t

    def advance(self, seconds: float) -> None:
        self.t += seconds


class FakeTtsProvider:
    """Chunks of `chunk_size` bytes. Set `fail_at_start` or `fail_after_chunks` to raise
    `ProviderError`; `calls` records every text it was asked to speak."""

    def __init__(
        self,
        name: str = "fake",
        chunk_size: int = 4,
        fail_at_start: bool = False,
        fail_after_chunks: int | None = None,
        chunk_delay_s: float = 0.0,
        clock: FakeClock | None = None,
    ) -> None:
        self.name = name
        self.chunk_size = chunk_size
        self.fail_at_start = fail_at_start
        self.fail_after_chunks = fail_after_chunks
        self.chunk_delay_s = chunk_delay_s
        self.clock = clock
        self.calls: list[str] = []

    async def synthesize(self, text: str, settings: VoiceSettings) -> AsyncIterator[bytes]:
        if not text:
            raise ValueError("empty text")
        self.calls.append(text)
        if self.fail_at_start:
            raise ProviderError(f"{self.name} is down")
        data = text.encode()
        for i, start in enumerate(range(0, len(data), self.chunk_size)):
            if self.fail_after_chunks is not None and i >= self.fail_after_chunks:
                raise ProviderError(f"{self.name} broke mid-stream")
            if self.clock is not None:
                self.clock.advance(self.chunk_delay_s)
            else:
                await asyncio.sleep(0)
            yield data[start : start + self.chunk_size]


class FakeStt:
    """Decodes what `FakeTtsProvider` produced. `override` forces a fixed transcript."""

    def __init__(self, override: str | None = None) -> None:
        self.override = override

    async def transcribe(self, pcm: bytes, sample_rate: int) -> str:
        return self.override if self.override is not None else pcm.decode()


class InMemoryAudioStore:
    def __init__(self) -> None:
        self.data: dict[str, bytes] = {}

    async def get(self, key: str) -> bytes | None:
        return self.data.get(key)

    async def put(self, key: str, audio: bytes) -> None:
        self.data[key] = audio
