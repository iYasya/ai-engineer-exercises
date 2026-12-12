"""Text normalisation, WER (via `jiwer`) and DER."""

from __future__ import annotations

from collections.abc import Sequence

from call_transcriber.models import SpeakerTurn


def normalize_text(text: str) -> str:
    """Lower-case, strip punctuation, collapse whitespace and spell numbers the same way on both
    sides (pick a rule and document it here). Must be idempotent."""
    raise NotImplementedError


def wer(reference: str, hypothesis: str, normalize: bool = True) -> float:
    """Word error rate with `jiwer`. An empty reference raises `ValueError`."""
    raise NotImplementedError


def der(
    reference: Sequence[SpeakerTurn],
    hypothesis: Sequence[SpeakerTurn],
    collar: float = 0.0,
) -> float:
    """Diarization error rate: (missed + false alarm + speaker confusion) / reference speech.

    Hypothesis speaker names are arbitrary, so map them to reference speakers with the best
    one-to-one assignment before counting confusion. Empty reference raises `ValueError`.
    """
    raise NotImplementedError
