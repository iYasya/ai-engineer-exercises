"""Test plan: product pixels stay unchanged (criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_fake_inpainter_does_change_product_pixels_without_compositing() -> None:
    """Sanity check of the fixture: the raw fake output differs inside the keep region."""
    pytest.skip(TODO)


def test_composite_keeps_product_pixels_bit_identical() -> None:
    pytest.skip(TODO)


def test_composite_takes_generated_pixels_in_background() -> None:
    pytest.skip(TODO)


def test_soft_mask_edge_blends_and_still_keeps_zero_mask_pixels() -> None:
    pytest.skip(TODO)


def test_size_mismatch_raises_value_error() -> None:
    pytest.skip(TODO)


def test_product_pixel_diff_is_zero_for_composited_result() -> None:
    pytest.skip(TODO)


def test_product_pixel_diff_counts_a_single_changed_value() -> None:
    pytest.skip(TODO)


def test_service_output_has_zero_pixel_diff_inside_mask() -> None:
    """End to end through SceneService."""
    pytest.skip(TODO)
