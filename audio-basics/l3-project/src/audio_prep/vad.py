"""Voice activity detection: an energy baseline and a Silero adapter."""

from __future__ import annotations

from audio_prep.models import Int16Array, SpeechSegment


class EnergyVad:
    """Baseline: a frame is speech when its RMS (in dBFS) is above `threshold_dbfs`."""

    def __init__(self, threshold_dbfs: float = -40.0, min_speech_ms: int = 100) -> None:
        """Raises `ValueError` when `threshold_dbfs > 0` or `min_speech_ms < 0`."""
        raise NotImplementedError

    def detect(self, pcm: Int16Array) -> list[SpeechSegment]:
        """Group consecutive speech frames into segments, dropping those shorter than
        `min_speech_ms`. Empty input returns an empty list."""
        raise NotImplementedError


class SileroVad:
    """Adapter over Silero VAD (needs the `silero` extra). Import `silero_vad` lazily in
    `__init__`/`detect`, never at module import time, and raise `RuntimeError` with an install
    hint when it is missing."""

    def detect(self, pcm: Int16Array) -> list[SpeechSegment]:
        """Return Silero's speech timestamps converted to seconds."""
        raise NotImplementedError


def segments_to_json(segments: list[SpeechSegment]) -> str:
    """Serialise segments as a JSON list of `{"start": float, "end": float}` objects."""
    raise NotImplementedError


def segments_from_json(text: str) -> list[SpeechSegment]:
    """Inverse of `segments_to_json`. Raises `ValueError` on malformed input."""
    raise NotImplementedError


def count_false_triggers(detected: list[SpeechSegment], truth: list[SpeechSegment]) -> int:
    """Number of detected segments that do not overlap any ground-truth segment."""
    raise NotImplementedError
