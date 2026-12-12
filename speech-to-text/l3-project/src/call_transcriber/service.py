"""The transcription service: engine + chunking + diarization + metrics logging."""

from __future__ import annotations

from pathlib import Path

from call_transcriber.config import Settings
from call_transcriber.diarization import Diarizer
from call_transcriber.engines import SttEngine
from call_transcriber.models import RunMetrics, Transcript


def compute_metrics(
    engine: str, audio_seconds: float, wall_seconds: float, cost_per_audio_hour: float
) -> RunMetrics:
    """RTF = wall / audio. Raises `ValueError` for `audio_seconds <= 0`."""
    raise NotImplementedError


class TranscriptionService:
    def __init__(self, engine: SttEngine, diarizer: Diarizer, settings: Settings) -> None:
        raise NotImplementedError

    def transcribe(self, audio: Path, duration: float) -> tuple[Transcript, RunMetrics]:
        """Plan chunks, transcribe each, merge, assign speakers, and log `RunMetrics`
        (engine, RTF, cost per audio hour) with `logging`. `duration` is given by the caller
        so tests need no audio decoding; the CLI reads it with ffprobe."""
        raise NotImplementedError
