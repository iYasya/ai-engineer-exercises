"""Test plan: the eval set, the comparison and the injection set."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_dataset_has_at_least_30_valid_rows() -> None:
    pytest.skip(TODO)


def test_injection_set_has_at_least_10_rows() -> None:
    pytest.skip(TODO)


def test_load_dataset_reports_bad_line_number() -> None:
    pytest.skip(TODO)


def test_evaluate_counts_accuracy_and_format_errors() -> None:
    """Report fields behind the `version | accuracy | format_errors` table."""
    pytest.skip(TODO)


def test_injection_tickets_never_reach_the_prompt_unescaped() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_injection_set_keeps_expected_labels() -> None:
    """Real model + active prompt: every `eval/injections.jsonl` row keeps its label."""
    pytest.skip(TODO)
