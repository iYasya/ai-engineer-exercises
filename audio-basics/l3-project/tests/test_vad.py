"""Test plan: replace each `pytest.skip` with a real test.

The energy-VAD tests use the synthetic tone-burst `speech_clip` fixture on purpose: tone bursts over
noise have exact ground truth and need no data download. Silero is a speech model and may not mark
pure tones as speech, so the Silero test uses real speech (LibriSpeech phrases) instead.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_energy_vad_finds_both_bursts(speech_clip: object) -> None:
    pytest.skip(TODO)


def test_energy_vad_silence_returns_no_segments() -> None:
    pytest.skip(TODO)


def test_energy_vad_drops_segments_shorter_than_min_speech() -> None:
    pytest.skip(TODO)


def test_invalid_energy_vad_arguments_raise() -> None:
    pytest.skip(TODO)


def test_segments_json_roundtrip() -> None:
    pytest.skip(TODO)


def test_segments_from_json_rejects_malformed_input() -> None:
    pytest.skip(TODO)


def test_count_false_triggers() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_silero_vad_finds_phrases_in_librispeech_mix() -> None:
    """Needs the `silero` extra and LibriSpeech `test-clean` (manual download).

    Build the task 5 recording: 5 phrases with known boundaries, 2 s pauses, white noise at 10 dB
    SNR. Every phrase must overlap at least one Silero segment.
    """
    pytest.skip(TODO)
