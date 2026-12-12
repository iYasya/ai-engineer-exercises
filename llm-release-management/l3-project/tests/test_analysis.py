"""Test plan: automated canary analysis and rollback (criteria 3 and 4).

Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_window_stats_counts_only_primary_records_of_the_bundle_in_the_window() -> None:
    pytest.skip(TODO)


def test_p95_uses_nearest_rank() -> None:
    pytest.skip(TODO)


def test_error_rate_and_mean_cost_are_computed() -> None:
    pytest.skip(TODO)


def test_judge_pass_rate_is_none_when_nothing_was_judged() -> None:
    pytest.skip(TODO)


def test_window_stats_with_no_records_raises() -> None:
    pytest.skip(TODO)


def test_healthy_canary_is_promoted() -> None:
    pytest.skip(TODO)


def test_fewer_than_200_samples_per_side_means_hold() -> None:
    """Default `min_samples` is 200."""
    pytest.skip(TODO)


def test_error_rate_increase_over_2pp_triggers_rollback() -> None:
    """Default threshold: more than +2 pp."""
    pytest.skip(TODO)


def test_p95_latency_over_plus_20_percent_triggers_rollback() -> None:
    """Default threshold: ratio above 1.2."""
    pytest.skip(TODO)


def test_cost_over_plus_10_percent_triggers_rollback() -> None:
    """Default threshold: ratio above 1.1."""
    pytest.skip(TODO)


def test_judge_pass_drop_over_5pp_triggers_rollback() -> None:
    """Default threshold: more than -5 pp."""
    pytest.skip(TODO)


def test_all_crossed_thresholds_are_listed_in_violations() -> None:
    pytest.skip(TODO)


def test_judge_compared_only_when_both_sides_have_it() -> None:
    pytest.skip(TODO)


def test_tick_promote_advances_the_rollout() -> None:
    pytest.skip(TODO)


def test_tick_in_shadow_phase_compares_shadow_records_and_promotes_to_5_percent() -> None:
    pytest.skip(TODO)


def test_tick_with_no_candidate_records_or_idle_rollout_holds() -> None:
    pytest.skip(TODO)


def test_tick_hold_changes_nothing() -> None:
    pytest.skip(TODO)


def test_tick_rollback_reverts_flag_and_registry_label_without_deploy() -> None:
    pytest.skip(TODO)


def test_tick_logs_each_action_with_violations() -> None:
    pytest.skip(TODO)


@pytest.mark.live
async def test_anthropic_judge_fails_an_empty_reply_and_passes_a_good_one() -> None:
    """Calls the real API with ANTHROPIC_API_KEY; deselected by default."""
    pytest.skip(TODO)
