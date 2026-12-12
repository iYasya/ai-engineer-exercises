"""Test plan: the champion gate. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_no_champion_passes_with_explicit_reason() -> None:
    pytest.skip(TODO)


def test_better_candidate_without_regressions_passes_and_is_registered() -> None:
    pytest.skip(TODO)


def test_worse_candidate_fails_and_nothing_is_registered() -> None:
    pytest.skip(TODO)


def test_equal_overall_metric_does_not_pass() -> None:
    pytest.skip(TODO)


def test_candidate_and_champion_are_compared_on_the_same_fixed_eval_set() -> None:
    pytest.skip(TODO)


def test_segment_drop_above_threshold_fails_even_if_overall_improves() -> None:
    """With `GateConfig(max_segment_drop=0.02)`: a 3 pp drop in one `sex` value fails."""
    pytest.skip(TODO)


def test_segment_drop_within_threshold_passes() -> None:
    """A 1.5 pp drop passes with the 0.02 threshold."""
    pytest.skip(TODO)


def test_small_segments_are_reported_but_not_gated() -> None:
    pytest.skip(TODO)


def test_segment_missing_in_candidate_is_a_regression() -> None:
    pytest.skip(TODO)


def test_failed_pipeline_ends_with_report_naming_the_metric_and_the_segments() -> None:
    pytest.skip(TODO)


def test_champion_alias_moves_only_after_successful_registration() -> None:
    pytest.skip(TODO)
