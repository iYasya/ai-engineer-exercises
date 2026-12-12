"""Processing of long files in parts without losing or duplicating words at the seams."""

from __future__ import annotations

from collections.abc import Sequence

from call_transcriber.models import ChunkWindow, Word


def plan_chunks(duration: float, chunk_seconds: float, overlap_seconds: float) -> list[ChunkWindow]:
    """Windows covering `[0, duration]`; each starts `chunk_seconds - overlap_seconds` after the
    previous one, the last is cut at `duration`.

    Raises `ValueError` when `chunk_seconds <= overlap_seconds` or `duration <= 0`.
    A file shorter than one chunk gives exactly one window.
    """
    raise NotImplementedError


def merge_chunks(chunks: Sequence[tuple[ChunkWindow, Sequence[Word]]]) -> list[Word]:
    """Join per-window word lists (absolute timestamps) into one list.

    Every spoken word appears exactly once: words that two windows both returned for the overlap
    are deduplicated (same text and nearly the same time), no word near a seam is dropped.
    The result is sorted by `start`.
    """
    raise NotImplementedError
