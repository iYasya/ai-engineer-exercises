"""Test plan: pass rate, per-label precision/recall, latency, cost, paired comparison."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_pass_rate_counts_abstention_as_miss() -> None:
    pytest.skip(TODO)


def test_per_label_precision_and_recall_on_flawed_model() -> None:
    pytest.skip(TODO)


def test_percentile_nearest_rank_and_bad_input() -> None:
    pytest.skip(TODO)


def test_cost_per_task_uses_explicit_pricing() -> None:
    pytest.skip(TODO)


def test_compute_metrics_rejects_run_not_covering_examples() -> None:
    pytest.skip(TODO)


def test_paired_differences_lists_wins_and_losses_vs_baseline() -> None:
    pytest.skip(TODO)


def test_baseline_and_model_scored_on_the_same_100_plus_examples() -> None:
    pytest.skip(TODO)
