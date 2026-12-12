"""Test plan: safety check, block log and provenance."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_real_person_without_consent_is_blocked() -> None:
    pytest.skip(TODO)


def test_real_person_with_confirmed_consent_is_allowed() -> None:
    pytest.skip(TODO)


def test_unsafe_prompt_and_unsafe_image_are_blocked_with_all_reasons() -> None:
    pytest.skip(TODO)


def test_blocked_job_never_reaches_the_generator() -> None:
    pytest.skip(TODO)


def test_blocked_case_is_logged_without_image_bytes_or_prompt_text() -> None:
    pytest.skip(TODO)


def test_output_video_carries_ai_generated_marker() -> None:
    """Mark `gpu` (needs `imageio-ffmpeg` from the `gpu` extra for a real MP4) unless you move
    that package to the core dependencies."""
    pytest.skip(TODO)


def test_provenance_roundtrip_and_frames_unchanged() -> None:
    """Mark `gpu`, as above."""
    pytest.skip(TODO)


def test_video_without_marker_reads_as_none() -> None:
    pytest.skip(TODO)
