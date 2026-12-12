"""Shared data types. Audio is raw bytes plus an explicit format, never implied."""

from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from enum import StrEnum
from typing import Literal

from pydantic import BaseModel


class AudioFormat(StrEnum):
    PCM16_24K = "pcm16_24k"  # browser / realtime API
    MULAW_8K = "mulaw_8k"  # Twilio Media Streams


@dataclass(frozen=True)
class AudioChunk:
    data: bytes
    format: AudioFormat

    def duration_ms(self) -> int:
        """Duration of this chunk in whole milliseconds, derived from the format's sample rate
        and sample width (PCM16 = 2 bytes/sample, mu-law = 1 byte/sample)."""
        raise NotImplementedError


class Slot(BaseModel):
    slot_id: str
    starts_at: datetime
    provider: str


class Booking(BaseModel):
    booking_id: str
    slot_id: str
    customer_name: str
    status: Literal["confirmed", "cancelled"] = "confirmed"


@dataclass(frozen=True)
class ToolCall:
    """A tool call the chat model asked for. `arguments` is the parsed JSON input; validate it
    before running the tool (an unknown name or bad arguments becomes an error `ToolResult`)."""

    call_id: str
    name: str
    arguments: dict[str, object]


@dataclass(frozen=True)
class ToolResult:
    """The outcome of one `ToolCall`, sent back to the model to continue the same turn."""

    call_id: str
    content: str
    is_error: bool = False


@dataclass
class HistoryItem:
    """One assistant or user message in the conversation history."""

    item_id: str
    role: Literal["user", "assistant"]
    text: str
    audio_total_ms: int | None = None  # assistant items: full length of the generated audio
    played_ms: int | None = None  # assistant items: how much the user actually heard


@dataclass
class Turn:
    """Timestamps (monotonic seconds) for one conversation turn; None until the stage happens."""

    turn_id: int
    user_speech_end: float | None = None
    stt_final: float | None = None
    llm_first_token: float | None = None
    tts_first_audio: float | None = None
    agent_first_audio: float | None = None  # first audio the client received
    stages: dict[str, float] = field(default_factory=dict)
