"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_output_length_matches_rate_ratio() -> None:
    pytest.skip(TODO)


def test_equal_rates_return_equal_copy() -> None:
    pytest.skip(TODO)


def test_non_positive_rate_raises() -> None:
    pytest.skip(TODO)


def test_tone_below_nyquist_keeps_its_frequency_and_level() -> None:
    pytest.skip(TODO)


def test_resample_48k_to_16k_suppresses_tone_above_new_nyquist() -> None:
    """A 12 kHz tone must vanish after 48k -> 16k; `naive_decimate` folds it to 4 kHz."""
    pytest.skip(TODO)


def test_naive_decimate_aliases_a_sweep() -> None:
    pytest.skip(TODO)
