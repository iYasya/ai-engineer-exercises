"""Test plan: the vertical slice against fakes (unit) and a deployment (integration/live)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_answer_cites_only_retrieved_policies() -> None:
    pytest.skip(TODO)


def test_passages_below_min_score_are_dropped() -> None:
    pytest.skip(TODO)


def test_no_relevant_passage_refuses_without_calling_the_model() -> None:
    pytest.skip(TODO)


def test_retrieval_is_limited_to_the_given_policy_ids() -> None:
    """Access control: P-2 must not leak when not listed."""
    pytest.skip(TODO)


def test_unknown_claim_raises_key_error() -> None:
    pytest.skip(TODO)


def test_token_usage_is_returned() -> None:
    pytest.skip(TODO)


def test_prompt_contains_case_history_and_passages() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_deployed_slice_meets_latency_nfr_under_load() -> None:
    """Load profile: 300+ requests at 2 RPS (`LoadTestConfig(rate_rps=2.0, total_requests=300+)`)
    through `run_load_test` against the deployed endpoint, the slice on `LOAD_TEST_MODEL`. Assert
    the measured p95 against your latency NFR and the error rate; record the p95 and pass/fail
    in the README.

    Deselected by default; run with `uv run pytest -m integration`.
    """
    pytest.skip(TODO)


@pytest.mark.live
def test_live_anthropic_adapter_returns_text_and_usage() -> None:
    """Needs ANTHROPIC_API_KEY; default model `config.ANSWER_MODEL`."""
    pytest.skip(TODO)
