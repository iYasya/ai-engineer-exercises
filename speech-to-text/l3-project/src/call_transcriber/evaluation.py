"""Reproducible eval over a labelled clip set."""

from __future__ import annotations

import time
from collections.abc import Callable, Sequence
from pathlib import Path

from pydantic import BaseModel

from call_transcriber.diarization import Diarizer
from call_transcriber.engines import SttEngine
from call_transcriber.models import SpeakerTurn


class WerClip(BaseModel):
    """A LibriSpeech `test-clean` clip with its reference transcript (single speaker, so no DER)."""

    audio: Path
    reference_text: str
    duration: float


class DerSegment(BaseModel):
    """An AMI (`edinburghcstr/ami`) segment with its reference RTTM (multi-speaker, so no WER)."""

    audio: Path
    reference_rttm: Path
    duration: float


class EvalManifest(BaseModel):
    wer_clips: list[WerClip]
    der_segments: list[DerSegment]


class EngineScore(BaseModel):
    engine: str
    wer: float  # normalised, over the WER clips
    der: float  # over the DER segments
    rtf: float  # processing seconds / audio seconds
    cost_per_audio_hour: float  # $ per audio hour (from `Settings`)
    wer_clips: int
    der_segments: int


def load_manifest(path: Path) -> EvalManifest:
    """Read the JSON manifest `{"wer_clips": [...], "der_segments": [...]}`.

    Raises `ValueError` when fewer than 20 WER clips or fewer than 5 DER segments are listed.
    """
    raise NotImplementedError


def load_rttm(path: Path) -> list[SpeakerTurn]:
    """Parse the `SPEAKER` lines of a reference RTTM file into turns."""
    raise NotImplementedError


def evaluate(
    engine: SttEngine,
    diarizer: Diarizer,
    manifest: EvalManifest,
    *,
    cost_per_audio_hour: float,
    clock: Callable[[], float] = time.perf_counter,
) -> EngineScore:
    """Score `engine` on the manifest: normalised WER from its words on `wer_clips`, DER from
    `diarizer` turns against `load_rttm(reference_rttm)` on `der_segments`, and RTF
    (`clock` seconds spent / audio seconds) over both sets. Corpus-level scores (total errors /
    total reference words, total DER error time / total reference speech), not a mean of per-clip
    rates. Deterministic for a deterministic engine, diarizer and `clock`."""
    raise NotImplementedError


def format_table(scores: Sequence[EngineScore]) -> str:
    """Markdown table `engine | WER | DER | RTF | $ per audio hour`: one row per engine, sorted by
    name, fixed column order and rounding."""
    raise NotImplementedError
