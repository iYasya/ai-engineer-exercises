"""Command line: `audio-prep INPUT --out OUT.wav --segments segments.json [--report]`."""

from __future__ import annotations

import sys
from collections.abc import Sequence

from audio_prep.models import Vad


def run(argv: Sequence[str], vad: Vad | None = None) -> int:
    """Decode the input, write the WAV, run VAD (default `EnergyVad`), write segments JSON and,
    with `--report`, print the report. Returns the process exit code: 0 on success, 2 on usage
    or `DecodeError` (message on stderr). `vad` is injectable so tests need neither ffmpeg nor
    torch."""
    raise NotImplementedError


def main() -> int:
    """Entry point of the `audio-prep` console script (see `[project.scripts]`)."""
    return run(sys.argv[1:])
