"""Test plan: real models. Deselected by default (`-m 'not live'`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_api_model_end_to_end_on_a_labelled_photo() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_vllm_open_vlm_end_to_end_on_a_labelled_photo() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_full_eval_on_50_photos_for_both_models() -> None:
    pytest.skip(TODO)
