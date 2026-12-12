"""Test plan: baseline and model runs on the same examples."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_rules_baseline_matches_keywords_case_insensitively() -> None:
    pytest.skip(TODO)


def test_rules_baseline_abstains_when_nothing_matches() -> None:
    pytest.skip(TODO)


def test_model_categoriser_parses_label_from_scripted_reply() -> None:
    pytest.skip(TODO)


def test_model_categoriser_keeps_out_of_set_answer_as_abstention() -> None:
    pytest.skip(TODO)


def test_model_categoriser_turns_api_error_into_error_prediction() -> None:
    pytest.skip(TODO)


def test_model_categoriser_defaults_to_the_cheap_model_from_config() -> None:
    pytest.skip(TODO)


def test_run_system_keeps_example_order_and_one_prediction_each() -> None:
    pytest.skip(TODO)


def test_run_system_respects_concurrency_limit() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_spike_runs_two_models_on_the_labelled_set() -> None:
    """Real `AsyncAnthropic()`: `run_system` with two `ModelCategoriser`s (`config.CHEAP_MODEL` and
    `config.STRONG_MODEL`) and the
    `RulesBaseline` over your 100+ examples; every example gets one prediction with token usage.
    Needs ANTHROPIC_API_KEY (or `ant auth login`); costs money."""
    pytest.skip(TODO)
