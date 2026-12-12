"""Core data types shared by every module."""

from __future__ import annotations

from pydantic import BaseModel, Field


class Word(BaseModel):
    """One recognised word. Times are seconds from the start of the whole recording."""

    text: str
    start: float = Field(ge=0)
    end: float = Field(ge=0)
    speaker: str | None = None


class SpeakerTurn(BaseModel):
    """A diarization turn: `speaker` talks from `start` to `end` (seconds)."""

    speaker: str
    start: float = Field(ge=0)
    end: float = Field(ge=0)


class Transcript(BaseModel):
    """Final result for one recording. `words` are sorted by `start`."""

    source: str
    duration: float
    engine: str
    words: list[Word]


class ChunkWindow(BaseModel):
    """A part of a long recording. `start`/`end` include the overlap with neighbours."""

    index: int
    start: float
    end: float


class RunMetrics(BaseModel):
    """What is logged after each run."""

    engine: str
    audio_seconds: float
    wall_seconds: float
    rtf: float
    cost_per_audio_hour: float
