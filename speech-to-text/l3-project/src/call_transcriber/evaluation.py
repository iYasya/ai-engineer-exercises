"""Reproducible eval over a labelled clip set."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel

from call_transcriber.diarization import Diarizer
from call_transcriber.engines import SttEngine
from call_transcriber.models import SpeakerTurn


class LabelledClip(BaseModel):
    audio: Path
    reference_text: str
    reference_turns: list[SpeakerTurn]
    duration: float


class EngineScore(BaseModel):
    engine: str
    wer_raw: float
    wer_normalized: float
    der: float
    clips: int


def load_manifest(path: Path) -> list[LabelledClip]:
    """Read a JSON list of clips. Raises `ValueError` when fewer than 20 clips are listed."""
    raise NotImplementedError


def evaluate(engine: SttEngine, diarizer: Diarizer, clips: Sequence[LabelledClip]) -> EngineScore:
    """Score `engine` on `clips`: WER (raw and normalised) from its words, DER from `diarizer`
    turns against `reference_turns`. Corpus-level scores (total errors / total reference words,
    total DER error time / total reference speech), not a mean of per-clip rates.
    Must be deterministic for a deterministic engine and diarizer."""
    raise NotImplementedError


def format_table(scores: Sequence[EngineScore]) -> str:
    """One row per engine, sorted by name, fixed column order and rounding."""
    raise NotImplementedError
