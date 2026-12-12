"""Test plan: replace each `pytest.skip` with a real test."""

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
def test_silero_vad_beats_energy_threshold_on_noisy_clip() -> None:
    """Needs the `silero` extra; compare `count_false_triggers` for both detectors."""
    pytest.skip(TODO)
