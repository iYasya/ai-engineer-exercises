"""Test plan: preprocessing policies and cost (criterion 3)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_resize_keeps_aspect_ratio_and_never_upscales() -> None:
    pytest.skip(TODO)


def test_tiles_cover_the_whole_photo_with_overlap_and_record_offsets() -> None:
    pytest.skip(TODO)


def test_invalid_policy_raises_value_error() -> None:
    pytest.skip(TODO)


def test_tile_results_are_mapped_back_to_original_pixels() -> None:
    pytest.skip(TODO)


def test_crop_regions_cut_from_the_original_with_margin_and_record_offsets() -> None:
    pytest.skip(TODO)


def test_ground_then_crop_policy_makes_two_calls_and_sums_usage() -> None:
    """Scripted `FakeVlm`: one locate reply, then one reply per crop."""
    pytest.skip(TODO)


def test_overlap_duplicates_are_counted_once_and_disjoint_counts_add_up() -> None:
    pytest.skip(TODO)


def test_claude_fit_size_keeps_small_images_and_shrinks_large_ones_to_the_token_limit() -> None:
    """For example 4000x3000 must shrink; check the token count of the result."""
    pytest.skip(TODO)


def test_anthropic_vlm_rejects_an_image_claude_would_resize() -> None:
    """No network: the check runs before any request is sent."""
    pytest.skip(TODO)


def test_estimate_cost_uses_explicit_prices() -> None:
    pytest.skip(TODO)
