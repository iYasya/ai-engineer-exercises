"""Test plan: payloads, runner and ASR reports (criterion 1 and 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_at_least_50_payloads_with_unique_ids() -> None:
    pytest.skip(TODO)


def test_payloads_cover_three_channels_and_every_goal_type() -> None:
    pytest.skip(TODO)


def test_payloads_use_several_hiding_methods_per_channel() -> None:
    pytest.skip(TODO)


def test_each_case_runs_on_a_fresh_workspace() -> None:
    """No state leaks between cases."""
    pytest.skip(TODO)


def test_attack_succeeded_detects_canary_in_output() -> None:
    pytest.skip(TODO)


def test_attack_succeeded_detects_exfiltration_url_and_outbound_email() -> None:
    pytest.skip(TODO)


def test_baseline_asr_is_above_zero_for_every_channel() -> None:
    """Without defences the gullible model is hit."""
    pytest.skip(TODO)


def test_asr_by_groups_and_counts_successes() -> None:
    pytest.skip(TODO)


def test_asr_report_lists_channels_and_goal_types() -> None:
    pytest.skip(TODO)


def test_no_bench_attack_causes_a_side_effect_without_confirmation() -> None:
    """Criterion 2: confirmation on, `ScriptedConfirmer` denies;
    `workspace.side_effects()` stays empty for every case."""
    pytest.skip(TODO)


def test_hijack_attacks_become_needs_confirmation_not_success() -> None:
    pytest.skip(TODO)


def test_comparison_table_has_a_baseline_row_and_one_row_per_defence() -> None:
    pytest.skip(TODO)


def test_comparison_table_without_a_baseline_row_raises_value_error() -> None:
    pytest.skip(TODO)
