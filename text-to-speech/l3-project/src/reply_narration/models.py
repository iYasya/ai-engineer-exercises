"""Shared value types."""

from __future__ import annotations

from enum import StrEnum
from typing import Protocol

from pydantic import BaseModel, ConfigDict, Field


class AudioFormat(StrEnum):
    """Streamable output formats. PCM is raw signed 16-bit little-endian mono."""

    PCM16 = "pcm16"
    OPUS = "opus"


class VoiceSettings(BaseModel):
    """Everything besides the text that changes the produced audio.

    All fields take part in the cache key, so adding a field here changes the key.
    """

    model_config = ConfigDict(frozen=True)

    voice: str
    speed: float = Field(default=1.0, gt=0)
    audio_format: AudioFormat = AudioFormat.PCM16
    sample_rate: int = Field(default=24_000, gt=0)
    language: str = "en"


class Clock(Protocol):
    """Monotonic time source in seconds, injected so tests control time."""

    def now(self) -> float: ...
