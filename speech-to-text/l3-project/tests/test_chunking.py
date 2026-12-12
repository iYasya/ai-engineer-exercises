"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_plan_covers_whole_duration_with_overlap() -> None:
    pytest.skip(TODO)


def test_short_file_gives_one_window() -> None:
    pytest.skip(TODO)


def test_invalid_overlap_raises() -> None:
    pytest.skip(TODO)


def test_two_hour_file_no_lost_words_at_boundaries() -> None:
    pytest.skip(TODO)


def test_two_hour_file_no_duplicated_words_at_boundaries() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_real_ffmpeg_chunking_matches_scripted_result() -> None:
    """Needs ffmpeg and the 70-min file: LibriSpeech `test-clean` clips concatenated, with the
    reference transcripts joined in the same order."""
    pytest.skip(TODO)
