"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_peak_dbfs_of_full_scale_is_zero_and_half_scale_is_minus_six() -> None:
    pytest.skip(TODO)


def test_peak_dbfs_of_silence_is_minus_inf() -> None:
    pytest.skip(TODO)


def test_clipped_ratio_counts_samples_on_the_rails() -> None:
    pytest.skip(TODO)


def test_speech_ratio_is_clamped_and_handles_zero_duration() -> None:
    pytest.skip(TODO)


def test_build_report_for_speech_clip(speech_clip: object) -> None:
    pytest.skip(TODO)
