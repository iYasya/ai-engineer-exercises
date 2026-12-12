"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_json_has_words_with_timestamps_and_speakers() -> None:
    pytest.skip(TODO)


def test_srt_cues_are_numbered_and_timed() -> None:
    pytest.skip(TODO)


def test_srt_splits_cues_on_speaker_change() -> None:
    pytest.skip(TODO)


def test_srt_splits_on_long_pause() -> None:
    pytest.skip(TODO)


def test_empty_transcript_gives_empty_srt() -> None:
    pytest.skip(TODO)
