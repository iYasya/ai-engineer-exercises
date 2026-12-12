"""Test infrastructure: a scripted chat model, fake STT/TTS and an in-memory transport.
No test touches the network. `store` is a seeded `FakeBookingStore`."""

from __future__ import annotations

import asyncio
from collections.abc import AsyncIterator, Sequence
from datetime import datetime
from typing import Literal

import pytest

from booking_voice.bookings import FakeBookingStore
from booking_voice.history import ConversationHistory
from booking_voice.models import AudioChunk, AudioFormat, ToolCall, ToolResult
from booking_voice.transport import TransportEvent

TODO = "not written yet"


class ScriptedChatModel:
    """Each `stream_reply` call plays the next scripted reply: a string is streamed word by word;
    a list is played item by item (strings word by word, `ToolCall`s as they are).
    `tool_results_seen` records the tool results every call received."""

    def __init__(self, replies: Sequence[str | Sequence[str | ToolCall]]) -> None:
        self._replies = list(replies)
        self.tool_results_seen: list[list[ToolResult]] = []

    async def stream_reply(
        self, history: ConversationHistory, tool_results: Sequence[ToolResult] = ()
    ) -> AsyncIterator[str | ToolCall]:
        self.tool_results_seen.append(list(tool_results))
        reply = self._replies.pop(0)
        steps: list[str | ToolCall] = [reply] if isinstance(reply, str) else list(reply)
        for step in steps:
            if isinstance(step, str):
                for word in step.split():
                    yield word + " "
            else:
                yield step


WORD_MS = 100
# Bytes in WORD_MS of audio: PCM16 24 kHz = 48 bytes/ms, mu-law 8 kHz = 8 bytes/ms.
_BYTES_PER_MS = {AudioFormat.PCM16_24K: 48, AudioFormat.MULAW_8K: 8}


class FakeStt:
    """Treats the audio bytes as UTF-8 text with zero-byte padding (what `FakeTts` makes), so
    fake TTS output round-trips, also when the utterance's chunks are joined."""

    async def transcribe(self, audio: AudioChunk) -> str:
        return " ".join(audio.data.replace(b"\0", b"").decode().split())


class FakeTts:
    """One chunk per word: the word and a space as UTF-8, zero-padded to exactly `WORD_MS` of
    audio in the requested format, so `AudioChunk.duration_ms()` and played-ms maths are real."""

    async def synthesize(self, text: str, audio_format: AudioFormat) -> AsyncIterator[AudioChunk]:
        size = WORD_MS * _BYTES_PER_MS[audio_format]
        for word in text.split():
            data = f"{word} ".encode()
            if len(data) > size:
                raise ValueError(f"word longer than {size} bytes: {word!r}")
            yield AudioChunk(data=data.ljust(size, b"\0"), format=audio_format)


class FakeSpeechDetector:
    """`SpeechDetector` for fake audio: a chunk with any non-zero byte is speech, an all-zero
    chunk is silence. Returns an edge only when the state flips."""

    def __init__(self) -> None:
        self.speaking = False

    def update(self, chunk: AudioChunk) -> Literal["speech_started", "speech_stopped"] | None:
        speech = any(chunk.data)
        if speech == self.speaking:
            return None
        self.speaking = speech
        return "speech_started" if speech else "speech_stopped"


class InMemoryTransport:
    """Feed events with `push`; inspect what the agent sent in `sent` and `cleared`."""

    def __init__(self, audio_format: AudioFormat = AudioFormat.PCM16_24K) -> None:
        self.audio_format = audio_format
        self._queue: asyncio.Queue[TransportEvent] = asyncio.Queue()
        self.sent: list[AudioChunk] = []
        self.marks: list[str] = []
        self.cleared = 0

    def push(self, event: TransportEvent) -> None:
        self._queue.put_nowait(event)

    async def events(self) -> AsyncIterator[TransportEvent]:
        while True:
            event = await self._queue.get()
            yield event
            if event.kind == "closed":
                return

    async def send_audio(self, chunk: AudioChunk) -> None:
        self.sent.append(chunk)

    async def clear(self) -> None:
        self.cleared += 1

    async def send_mark(self, name: str) -> None:
        self.marks.append(name)


@pytest.fixture
def store() -> FakeBookingStore:
    return FakeBookingStore(day=datetime(2027, 1, 15))


@pytest.fixture
def transport() -> InMemoryTransport:
    return InMemoryTransport()


@pytest.fixture
def history() -> ConversationHistory:
    return ConversationHistory()
