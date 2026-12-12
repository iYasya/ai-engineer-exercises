"""Test plan: pipeline, metadata and reproducibility (criterion 2), safety (3), API."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_record_stores_model_revision_lora_seed_and_params() -> None:
    pytest.skip(TODO)


def test_record_stores_input_mask_and_output_hashes_and_environment() -> None:
    pytest.skip(TODO)


def test_reproduce_returns_identical_image_for_same_inputs() -> None:
    pytest.skip(TODO)


def test_reproduce_rejects_a_different_photo_or_mask() -> None:
    pytest.skip(TODO)


def test_reproduce_unknown_id_raises_key_error() -> None:
    pytest.skip(TODO)


def test_different_seed_gives_a_different_image() -> None:
    pytest.skip(TODO)


def test_mask_size_mismatch_raises_value_error() -> None:
    pytest.skip(TODO)


def test_controlnet_request_without_scale_is_rejected() -> None:
    pytest.skip(TODO)


def test_blocked_prompt_never_reaches_the_inpainter() -> None:
    pytest.skip(TODO)


def test_blocked_prompt_is_logged_and_nothing_is_stored() -> None:
    pytest.skip(TODO)


def test_blocked_generated_image_is_logged_and_not_stored() -> None:
    pytest.skip(TODO)


def test_blocked_event_does_not_leak_the_full_prompt() -> None:
    pytest.skip(TODO)


def test_output_png_carries_ai_generated_marking() -> None:
    pytest.skip(TODO)


def test_marking_survives_png_roundtrip_and_pixels_are_unchanged() -> None:
    pytest.skip(TODO)


def test_read_marking_of_unmarked_png_is_empty() -> None:
    pytest.skip(TODO)


@pytest.mark.anyio
async def test_api_post_scenes_returns_png_and_image_id_header() -> None:
    """API tests: `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=create_app(service)))`."""
    pytest.skip(TODO)


@pytest.mark.anyio
async def test_api_returns_451_for_blocked_prompt_naming_only_the_category() -> None:
    pytest.skip(TODO)


@pytest.mark.anyio
async def test_api_returns_422_for_invalid_request() -> None:
    pytest.skip(TODO)


@pytest.mark.anyio
async def test_api_get_record_and_404_for_unknown_id() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_diffusers_inpainting_same_seed_same_image_on_gpu() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_transformers_safety_classifier_blocks_a_known_unsafe_prompt() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_compvis_safety_checker_flags_a_known_nsfw_image_and_passes_a_clean_one() -> None:
    """Loads the real `CompVis/stable-diffusion-safety-checker` (download = network): a known
    NSFW test image is blocked with category "nsfw", a plain product photo passes."""
    pytest.skip(TODO)
