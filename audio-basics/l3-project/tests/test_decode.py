"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_ffmpeg_args_request_s16le_mono_16k_on_stdout() -> None:
    pytest.skip(TODO)


def test_missing_input_raises_decode_error() -> None:
    pytest.skip(TODO)


def test_odd_byte_output_raises_decode_error() -> None:
    """Fake the subprocess to return an odd number of bytes."""
    pytest.skip(TODO)


def test_ffmpeg_not_installed_raises_decode_error() -> None:
    pytest.skip(TODO)


def test_write_wav_roundtrip_is_pcm16_mono_16k() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_decodes_stereo_44k_mp3_to_mono_16k() -> None:
    """Needs ffmpeg: generate an MP3 with ffmpeg itself, then decode and check duration."""
    pytest.skip(TODO)
