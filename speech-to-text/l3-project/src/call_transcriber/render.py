"""Output formats."""

from __future__ import annotations

from call_transcriber.models import Transcript


def to_json(transcript: Transcript) -> str:
    """JSON with `source`, `duration`, `engine` and `words` (text, start, end, speaker)."""
    raise NotImplementedError


def to_srt(transcript: Transcript, max_chars: int = 42, max_gap: float = 1.0) -> str:
    """SRT cues, numbered from 1, `HH:MM:SS,mmm --> HH:MM:SS,mmm`.

    A cue ends at a speaker change, at a pause longer than `max_gap` seconds, or when it would
    exceed `max_chars`. Each cue text starts with `<speaker>: ` when the speaker is known.
    An empty transcript gives an empty string.
    """
    raise NotImplementedError
