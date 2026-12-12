"""Command line (`call-transcriber`):

- `call-transcriber transcribe AUDIO --config CONFIG.toml --out-dir DIR`
- `call-transcriber eval MANIFEST.json --config A.toml [--config B.toml ...]`
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from call_transcriber.diarization import Diarizer


def probe_duration(audio: Path) -> float:
    """Duration of `audio` in seconds via `ffprobe -v error -show_entries format=duration
    -of csv=p=0`. Raises `FileNotFoundError` for a missing file and `RuntimeError` when ffprobe
    is not on PATH, exits non-zero or prints something that is not a positive number."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None, diarizer: Diarizer | None = None) -> int:
    """`transcribe`: load the settings, `build_engine`, run `TranscriptionService` with the
    duration from `probe_duration`, write `<stem>.json` and `<stem>.srt` into `--out-dir`.
    `eval` (the reproducible eval script): `load_manifest`, `evaluate` every configured engine
    with the same diarizer, print `format_table`.

    `argv` defaults to `sys.argv[1:]`. Returns 0 on success, 2 on a usage error, a missing file
    or a manifest with fewer than 20 WER clips or 5 DER segments (message on stderr).
    `diarizer` defaults to `PyannoteDiarizer`; tests inject `ScriptedDiarizer` and monkeypatch
    `build_engine` and `probe_duration`, so they need no audio, ffmpeg or models."""
    raise NotImplementedError
