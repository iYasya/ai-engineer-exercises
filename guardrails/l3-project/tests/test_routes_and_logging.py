"""Test plan: per-route configuration and the decision log (criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_each_route_runs_only_its_own_rails() -> None:
    pytest.skip(TODO)


def test_unknown_route_raises_key_error() -> None:
    pytest.skip(TODO)


def test_config_naming_unregistered_rail_is_rejected() -> None:
    pytest.skip(TODO)


def test_config_without_fail_mode_is_rejected() -> None:
    pytest.skip(TODO)


def test_every_decision_is_logged_with_rail_score_verdict_and_latency() -> None:
    pytest.skip(TODO)


def test_score_at_threshold_blocks_and_below_allows() -> None:
    pytest.skip(TODO)


def test_blocked_input_skips_output_rails() -> None:
    pytest.skip(TODO)


def test_output_rail_blocks_a_harmful_completion() -> None:
    pytest.skip(TODO)


def test_logging_decision_log_emits_one_json_line_per_decision() -> None:
    pytest.skip(TODO)
