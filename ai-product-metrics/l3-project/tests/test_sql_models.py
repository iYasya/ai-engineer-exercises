"""Part 2: SQL models for funnel, retention, acceptance."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_funnel_steps_are_monotonically_non_increasing() -> None:
    """"""
    pytest.skip(TODO)


def test_funnel_counts_return_within_7_days_only() -> None:
    """Boundary: day 7 vs day 8."""
    pytest.skip(TODO)


def test_funnel_uses_eligible_users_as_the_first_step() -> None:
    """Users never shown the entry point still count."""
    pytest.skip(TODO)


def test_cohort_retention_week0_is_100_percent() -> None:
    """"""
    pytest.skip(TODO)


def test_cohort_retention_covers_four_weeks() -> None:
    """Weeks 0..4 per cohort."""
    pytest.skip(TODO)


def test_sql_acceptance_matches_python_acceptance() -> None:
    """Cross-check with acceptance_by_segment."""
    pytest.skip(TODO)


def test_acceptance_ignores_duplicated_events() -> None:
    """"""
    pytest.skip(TODO)


def test_unknown_sql_model_raises_file_not_found() -> None:
    """"""
    pytest.skip(TODO)


def test_sql_edit_share_matches_python_edit_share() -> None:
    """Edited share from sql/edit_share.sql vs `mean_edit_share` inputs on the seeded data."""
    pytest.skip(TODO)


def test_seed_has_500_users_two_segments_and_eight_weeks() -> None:
    """`free` and `pro`; events span 8 weeks."""
    pytest.skip(TODO)


def test_seeded_release_raises_acceptance_but_not_task_time() -> None:
    """Around the release date, acceptance of the new `prompt_version` is higher than of the old
    one, while the median `task_completed` duration does not improve: the proxy metric diverges
    from the outcome, the case the release review (part 4) writes about."""
    pytest.skip(TODO)
