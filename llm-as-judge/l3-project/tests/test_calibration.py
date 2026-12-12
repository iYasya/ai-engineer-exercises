"""Test plan for calibration and metrics (criterion 3)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_confusion_counts_the_four_cells() -> None:
    pytest.skip(TODO)


def test_tpr_and_tnr_values_on_a_known_example() -> None:
    pytest.skip(TODO)


def test_tpr_raises_without_human_pass_examples() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_is_deterministic_for_a_seed() -> None:
    pytest.skip(TODO)


def test_bootstrap_interval_contains_the_estimate_and_is_wider_for_fewer_examples() -> None:
    pytest.skip(TODO)


def test_perfect_judge_gives_tpr_and_tnr_of_one() -> None:
    """Use `RuleJudgeClient(lambda user: "[BAD]" not in user)` on the test split."""
    pytest.skip(TODO)


def test_calibrate_matches_the_error_rates_of_a_noisy_judge() -> None:
    """`NoisyJudgeClient(fnr=0.1, fpr=0.2)`: TPR near 0.9 and TNR near 0.8, inside the CIs."""
    pytest.skip(TODO)


def test_calibrate_refuses_examples_outside_the_test_split() -> None:
    pytest.skip(TODO)


def test_meets_threshold_requires_both_tpr_and_tnr() -> None:
    pytest.skip(TODO)


def test_report_markdown_has_intervals_threshold_prompt_version_and_model() -> None:
    pytest.skip(TODO)


def test_corrected_pass_rate_recovers_the_true_rate() -> None:
    pytest.skip(TODO)


def test_corrected_pass_rate_rejects_a_judge_no_better_than_chance() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_judge_on_a_small_dev_sample_returns_valid_verdicts() -> None:
    """Needs ANTHROPIC_API_KEY. Run with `uv run pytest -m live`."""
    pytest.skip(TODO)
