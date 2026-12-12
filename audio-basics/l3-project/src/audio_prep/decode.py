"""Decoding anything `ffmpeg` can read into PCM16 mono 16 kHz."""

from __future__ import annotations

from pathlib import Path

from audio_prep.models import Int16Array


class DecodeError(Exception):
    """The input is missing, unreadable by ffmpeg, or ffmpeg is not installed."""


def build_ffmpeg_args(source: Path) -> list[str]:
    """Return the `ffmpeg` argv that writes raw s16le mono 16 kHz PCM to stdout.

    Resampling is done by ffmpeg (`-ar 16000 -ac 1`), so it applies its anti-aliasing filter.
    Pure function: no process is started, so it is testable without ffmpeg.
    """
    raise NotImplementedError


def decode_to_pcm16(source: Path) -> Int16Array:
    """Decode `source` (any format ffmpeg reads) to mono 16 kHz int16 samples.

    Raises `DecodeError` when the file does not exist, ffmpeg exits non-zero, ffmpeg is not on
    PATH, or the output length is not a whole number of samples.
    """
    raise NotImplementedError


def write_wav(pcm: Int16Array, destination: Path) -> None:
    """Write `pcm` as a PCM16 mono 16 kHz WAV file (use `soundfile`)."""
    raise NotImplementedError
