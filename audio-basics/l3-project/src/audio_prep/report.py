"""Per-file statistics."""

from __future__ import annotations

from audio_prep.models import AudioReport, Int16Array, SpeechSegment


def peak_dbfs(pcm: Int16Array) -> float:
    """Peak absolute sample in dB relative to full scale; `-inf` for silence or empty input."""
    raise NotImplementedError


def clipped_ratio(pcm: Int16Array) -> float:
    """Share of samples at the int16 rails (`-32768` or `32767`); 0.0 for empty input."""
    raise NotImplementedError


def speech_ratio(segments: list[SpeechSegment], duration_s: float) -> float:
    """Total speech time divided by `duration_s`, clamped to [0, 1]; 0.0 when duration is 0."""
    raise NotImplementedError


def build_report(pcm: Int16Array, segments: list[SpeechSegment]) -> AudioReport:
    """Assemble an `AudioReport` for 16 kHz mono `pcm` and its VAD `segments`."""
    raise NotImplementedError
