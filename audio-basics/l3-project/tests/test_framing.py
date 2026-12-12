"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_pcm16_to_float32_range_and_extremes() -> None:
    """-32768 -> -1.0, 32767 -> just below 1.0, dtype float32."""
    pytest.skip(TODO)


def test_odd_length_bytes_raise_value_error() -> None:
    pytest.skip(TODO)


def test_frames_are_exactly_frame_bytes_long() -> None:
    pytest.skip(TODO)


def test_chunk_boundaries_not_dividing_frame_size() -> None:
    """Feed 1, 7, 333, 641 byte chunks (odd sizes split samples)."""
    pytest.skip(TODO)


def test_no_gaps_or_duplicates_for_random_chunking() -> None:
    """Property: frames + flush == input bytes, for many random chunk splits."""
    pytest.skip(TODO)


def test_empty_chunks_are_ignored() -> None:
    pytest.skip(TODO)


def test_flush_returns_remainder_and_resets() -> None:
    pytest.skip(TODO)


def test_iter_frames_is_lazy() -> None:
    pytest.skip(TODO)


def test_iter_frames_pad_last_zero_pads_or_drops() -> None:
    pytest.skip(TODO)
