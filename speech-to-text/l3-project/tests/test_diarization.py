"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_word_gets_speaker_with_largest_overlap() -> None:
    pytest.skip(TODO)


def test_word_in_gap_gets_nearest_speaker() -> None:
    pytest.skip(TODO)


def test_no_turns_leaves_speaker_none() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_pyannote_diarizer_finds_two_speakers_on_sample_call() -> None:
    """Needs the `local` extra, `HF_TOKEN` and a real two-speaker clip."""
    pytest.skip(TODO)
