"""Test plan: the three classifier rails. No network: HTTP rails run on `httpx2.MockTransport`
with responses shaped like the real API's."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_moderation_rail_scores_the_highest_category_and_names_it() -> None:
    pytest.skip(TODO)


def test_moderation_rail_raises_on_http_error_or_malformed_body() -> None:
    pytest.skip(TODO)


def test_moderation_rail_sends_the_model_from_settings_and_a_bearer_key() -> None:
    pytest.skip(TODO)


def test_llama_guard_rail_maps_unsafe_to_1_and_safe_to_0_with_category() -> None:
    pytest.skip(TODO)


def test_llama_guard_rail_raises_on_an_unparseable_verdict() -> None:
    pytest.skip(TODO)


def test_llm_classifier_rail_defaults_to_haiku_with_low_effort_and_no_temperature() -> None:
    """Fake `AsyncAnthropic`: the request carries `claude-haiku-5-5` from settings,
    `output_config.effort == "low"`, thinking disabled, and no `temperature`."""
    pytest.skip(TODO)


def test_two_different_classifiers_can_be_configured_on_one_route() -> None:
    """Criterion 1: moderation + Llama Guard (or the LLM rail) on the same route."""
    pytest.skip(TODO)
