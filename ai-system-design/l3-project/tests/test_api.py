"""Test plan: HTTP API. Replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_missing_or_unknown_api_key_is_401() -> None:
    pytest.skip(TODO)


def test_ask_returns_answer_with_sources_from_own_tenant_only() -> None:
    pytest.skip(TODO)


def test_ask_over_quota_is_429_with_retry_after() -> None:
    pytest.skip(TODO)


def test_ask_when_all_models_fail_is_503() -> None:
    pytest.skip(TODO)


def test_post_document_returns_202_and_job_id() -> None:
    pytest.skip(TODO)


def test_get_job_of_another_tenant_is_404() -> None:
    pytest.skip(TODO)
