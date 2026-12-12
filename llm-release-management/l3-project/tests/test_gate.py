"""Test plan: PR eval gate (criterion 1).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_gate_passes_when_pass_rate_and_regressions_are_within_thresholds() -> None:
    pytest.skip(TODO)


def test_gate_fails_on_low_pass_rate() -> None:
    pytest.skip(TODO)


def test_gate_fails_on_regression_even_with_high_pass_rate() -> None:
    pytest.skip(TODO)


def test_gate_lists_every_violated_rule() -> None:
    pytest.skip(TODO)


def test_gate_with_empty_cases_raises() -> None:
    pytest.skip(TODO)


def test_changed_bundle_files_filters_bundle_definitions() -> None:
    pytest.skip(TODO)


def test_load_bundle_spec_parses_yaml_and_rejects_unknown_fields() -> None:
    pytest.skip(TODO)


def test_gate_command_publishes_the_bundle_file_and_exits_1_on_failure() -> None:
    pytest.skip(TODO)


def test_failing_gate_blocks_the_rollout_command() -> None:
    pytest.skip(TODO)


def test_llm_eval_runner_passes_cases_whose_reply_includes_every_required_string() -> None:
    """Drive `LlmEvalRunner` with `ScriptedLLM`; an exception from the client fails that case."""
    pytest.skip(TODO)


def test_load_cases_rejects_bad_lines_duplicate_ids_and_fewer_than_50_cases() -> None:
    pytest.skip(TODO)
