"""Test plan: baseline comparison (criterion 1). The 15-question run itself is a deliverable."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_quality_score_is_share_of_cited_reference_facts() -> None:
    pytest.skip(TODO)


def test_quality_score_ignores_facts_without_source_reference() -> None:
    pytest.skip(TODO)


def test_quality_score_empty_reference_facts_raises() -> None:
    pytest.skip(TODO)


def test_summarise_computes_means_and_nearest_rank_percentiles() -> None:
    pytest.skip(TODO)


def test_summarise_requires_one_outcome_per_question() -> None:
    pytest.skip(TODO)


def test_compare_requires_at_least_15_questions() -> None:
    """Use `question_set[:14]`."""
    pytest.skip(TODO)


def test_compare_returns_results_in_question_order() -> None:
    pytest.skip(TODO)


def test_single_agent_baseline_returns_outcome_with_usage_cost_and_latency() -> None:
    """Scripted `AsyncAnthropic` (autospec + `AsyncMock` `messages.create`) and a fake clock."""
    pytest.skip(TODO)


def test_supervisor_system_sums_usage_and_cost_over_steps() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_multi_agent_vs_baseline_on_15_questions() -> None:
    """Needs ANTHROPIC_API_KEY. Produces the numbers for the README table."""
    pytest.skip(TODO)
