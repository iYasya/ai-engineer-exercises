"""Criterion 3: shared preprocessing, EXIF orientation, original-image coordinates."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_load_image_applies_exif_orientation_and_swaps_size() -> None:
    """Use `make_jpeg(orientation=6)`: a 120x80 file becomes 80x120."""
    pytest.skip(TODO)


def test_load_image_converts_rgba_and_palette_to_rgb() -> None:
    pytest.skip(TODO)


def test_load_image_rejects_non_image_bytes() -> None:
    pytest.skip(TODO)


def test_preprocess_output_is_float32_3hw_matching_spec() -> None:
    """Mark `heavy`."""
    pytest.skip(TODO)


def test_preprocess_is_identical_in_training_and_serving_path() -> None:
    """Mark `heavy`: `torch.equal` on `PhotoDataset(...)[i][0]` and the `last_batch[0]` the fake
    classifier received from `PhotoChecker.check` for the same file bytes."""
    pytest.skip(TODO)


def test_to_original_coords_undoes_scale_and_padding() -> None:
    pytest.skip(TODO)


def test_to_original_coords_clips_to_image_bounds() -> None:
    pytest.skip(TODO)


def test_to_original_coords_rejects_box_fully_outside() -> None:
    pytest.skip(TODO)


def test_check_returns_boxes_in_original_coordinates_for_exif_rotated_upload() -> None:
    pytest.skip(TODO)


def test_check_drops_detections_outside_the_image() -> None:
    pytest.skip(TODO)


def test_check_rejects_undecodable_bytes() -> None:
    pytest.skip(TODO)


def test_post_check_returns_200_with_breed_and_boxes() -> None:
    """Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=create_app(
    checker)), base_url="http://test")` in an `@pytest.mark.anyio` test (anyio ships with
    Starlette). Not `fastapi.testclient.TestClient`: it needs `httpx`, which is not installed."""
    pytest.skip(TODO)


def test_post_check_returns_415_for_non_image_upload() -> None:
    pytest.skip(TODO)


def test_post_check_returns_422_when_file_missing() -> None:
    pytest.skip(TODO)


def test_load_classifier_serves_the_trained_checkpoint_with_its_training_spec() -> None:
    """Mark `heavy`: train a tiny model (pretrained=False), load it, check `spec` and breeds."""
    pytest.skip(TODO)


def test_post_check_returns_422_when_no_cat_or_dog_found() -> None:
    """A `FakeDetector` with no detections: the detail says there is no cat or dog."""
    pytest.skip(TODO)


def test_load_detector_returns_boxes_in_model_input_pixels() -> None:
    """Mark `live`: downloads the pretrained COCO weights."""
    pytest.skip(TODO)


def test_load_detector_keeps_only_cat_and_dog_above_threshold() -> None:
    """Mark `live`: COCO labels 17 and 18 only."""
    pytest.skip(TODO)


def test_load_classifier_rejects_missing_checkpoint() -> None:
    pytest.skip(TODO)
