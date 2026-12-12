"""Test plan: box conversion and IoU (criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_norm_1000_yxyx_box_converts_to_original_pixels_on_image_with_known_coordinates() -> None:
    pytest.skip(TODO)


def test_abs_sent_box_scales_back_from_downscaled_image() -> None:
    pytest.skip(TODO)


def test_box_found_in_a_crop_is_shifted_by_the_crop_offset() -> None:
    pytest.skip(TODO)


def test_box_in_a_downscaled_tile_is_scaled_by_region_size_then_shifted() -> None:
    pytest.skip(TODO)


def test_box_is_clamped_to_the_photo_and_normalised() -> None:
    pytest.skip(TODO)


def test_zero_area_or_non_finite_box_raises_value_error() -> None:
    pytest.skip(TODO)


def test_iou_of_identical_boxes_is_one_and_of_disjoint_boxes_is_zero() -> None:
    pytest.skip(TODO)
