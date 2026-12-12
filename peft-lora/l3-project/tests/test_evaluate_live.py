"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_anthropic_extractor_returns_text_for_one_prompt() -> None:
    pytest.skip(TODO)


@pytest.mark.gpu
def test_hf_extractor_base_and_tuned_return_json_for_one_prompt() -> None:
    pytest.skip(TODO)
