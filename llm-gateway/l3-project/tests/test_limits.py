"""Test plan: RPM/TPM limits and budgets across replicas."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_request_over_rpm_limit_raises_rate_limited_with_retry_after() -> None:
    pytest.skip(TODO)


def test_estimate_plus_max_tokens_over_tpm_raises_rate_limited() -> None:
    pytest.skip(TODO)


def test_rpm_token_is_returned_when_tpm_rejects_the_request() -> None:
    pytest.skip(TODO)


def test_settle_gives_back_difference_between_reservation_and_actual() -> None:
    pytest.skip(TODO)


def test_settle_charges_the_overrun_when_actual_exceeds_reservation() -> None:
    pytest.skip(TODO)


def test_settle_with_zero_after_failed_call_refunds_everything() -> None:
    pytest.skip(TODO)


def test_bucket_refills_over_time_and_never_exceeds_capacity() -> None:
    pytest.skip(TODO)


def test_cost_larger_than_capacity_is_never_allowed() -> None:
    pytest.skip(TODO)


def test_two_replicas_sharing_a_store_enforce_one_tpm_limit() -> None:
    pytest.skip(TODO)


def test_concurrent_requests_through_three_replicas_never_exceed_the_limit() -> None:
    pytest.skip(TODO)


def test_one_team_at_its_limit_does_not_affect_another_team() -> None:
    pytest.skip(TODO)


def test_budget_exceeded_after_spend_reaches_max_budget() -> None:
    pytest.skip(TODO)


def test_team_budget_is_shared_by_all_keys_of_the_team() -> None:
    pytest.skip(TODO)


def test_budget_resets_after_budget_duration() -> None:
    pytest.skip(TODO)


def test_concurrent_spend_records_from_two_replicas_lose_no_updates() -> None:
    pytest.skip(TODO)


def test_cost_usd_matches_price_per_million_tokens() -> None:
    pytest.skip(TODO)
