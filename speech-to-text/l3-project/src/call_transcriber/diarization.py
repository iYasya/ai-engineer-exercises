"""Speaker diarization and merging it with word timestamps."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path
from typing import Protocol

from call_transcriber.models import SpeakerTurn, Word


class Diarizer(Protocol):
    def diarize(self, audio: Path) -> list[SpeakerTurn]:
        """Speaker turns for the whole file, sorted by `start`."""
        ...


class ScriptedDiarizer:
    """Test fake: returns fixed turns."""

    def __init__(self, turns: Sequence[SpeakerTurn]) -> None:
        self._turns = list(turns)

    def diarize(self, audio: Path) -> list[SpeakerTurn]:
        return [t.model_copy() for t in self._turns]


class PyannoteDiarizer:
    """`pyannote.audio` pipeline (extra `local`). Import lazily.

    The pretrained pipelines are gated on Hugging Face: load `checkpoint` with
    `Pipeline.from_pretrained(checkpoint, token=hf_token)` (pyannote.audio 4.x; the old
    `use_auth_token` keyword is gone), `hf_token` defaulting to the `HF_TOKEN` environment
    variable. `from_pretrained` returns `None` instead of raising when the download is refused
    (bad token, model conditions not accepted). Raise `RuntimeError` with an install/token hint
    when the extra or the token is missing or the pipeline is `None`. In `diarize`, the call
    returns an output whose `speaker_diarization` annotation yields `(turn, speaker)` pairs.
    Loading downloads weights, so only `heavy` tests construct it."""

    def __init__(
        self,
        checkpoint: str = "pyannote/speaker-diarization-community-1",
        hf_token: str | None = None,
    ) -> None:
        raise NotImplementedError

    def diarize(self, audio: Path) -> list[SpeakerTurn]:
        raise NotImplementedError


def assign_speakers(words: Sequence[Word], turns: Sequence[SpeakerTurn]) -> list[Word]:
    """Return copies of `words` with `speaker` set to the turn that overlaps the word most.

    A word in no turn (silence gap) gets the nearest turn's speaker; with no turns at all
    `speaker` stays `None`. Overlapping turns: the longer overlap wins. Input is not mutated.
    """
    raise NotImplementedError
