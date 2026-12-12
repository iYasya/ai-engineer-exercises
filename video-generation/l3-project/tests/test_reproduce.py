"""Test plan: stored metadata, reproduction and per-frame similarity."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_metadata_stores_model_revision_seed_frames_fps_and_params() -> None:
    pytest.skip(TODO)


def test_random_seed_is_picked_and_recorded_when_request_has_none() -> None:
    pytest.skip(TODO)


def test_same_metadata_in_same_environment_reproduces_identical_frames() -> None:
    """Assert `clip_similarity` (mean per-frame SSIM) >= 0.99 and `reproduce_and_check` is True."""
    pytest.skip(TODO)


def test_different_seed_gives_frames_below_threshold() -> None:
    pytest.skip(TODO)


def test_frame_similarity_is_one_for_identical_and_lower_for_different() -> None:
    pytest.skip(TODO)


def test_shape_or_frame_count_mismatch_raises_value_error() -> None:
    pytest.skip(TODO)


def test_environment_mismatch_refuses_to_claim_reproducibility() -> None:
    pytest.skip(TODO)


def test_changed_input_image_hash_is_rejected() -> None:
    pytest.skip(TODO)


def test_stored_video_is_decoded_and_compared_with_the_regenerated_clip() -> None:
    """Worker output -> `FakeVideoEncoder.decode` -> `reproduce_and_check`."""
    pytest.skip(TODO)
