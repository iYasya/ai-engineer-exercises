"""STT engines behind one Protocol. `ScriptedEngine` is a working fake for tests."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from call_transcriber.config import Settings
from call_transcriber.models import Word


class SttEngine(Protocol):
    name: str

    def transcribe(self, audio: Path, start: float, end: float) -> list[Word]:
        """Words spoken between `start` and `end` seconds of `audio`, with timestamps relative
        to the start of the whole file (not the window). A word that crosses a window edge may
        be returned by both of two neighbouring windows; callers must cope with that."""
        ...


class ScriptedEngine:
    """Test fake: returns the words of a fixed script that overlap the requested window."""

    name = "scripted"

    def __init__(self, words: Sequence[Word]) -> None:
        self._words = list(words)
        self.calls: list[tuple[float, float]] = []

    def transcribe(self, audio: Path, start: float, end: float) -> list[Word]:
        self.calls.append((start, end))
        return [w.model_copy() for w in self._words if w.end > start and w.start < end]


class LocalWhisperEngine:
    """`faster-whisper` (extra `local`). Import it lazily inside `__init__`/`transcribe`;
    use `word_timestamps=True` and the `vad_filter` / `initial_prompt` from `Settings`."""

    def __init__(self, settings: Settings) -> None:
        raise NotImplementedError

    name = "local"

    def transcribe(self, audio: Path, start: float, end: float) -> list[Word]:
        raise NotImplementedError


class ApiEngine:
    """A provider STT API (extra `api`) with word-level timestamps."""

    def __init__(self, settings: Settings) -> None:
        raise NotImplementedError

    name = "api"

    def transcribe(self, audio: Path, start: float, end: float) -> list[Word]:
        raise NotImplementedError


def build_engine(settings: Settings) -> SttEngine:
    """Pick the engine by `settings.engine`. Raises `ValueError` for an unknown value."""
    raise NotImplementedError
