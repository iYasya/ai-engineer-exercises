"""Test plan: Idempotency-Key, 202 + job, signed webhooks, deprecation (use `client`, `llm`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_post_generation_is_202_with_location_to_job() -> None:
    pytest.skip(TODO)


def test_job_status_has_poll_interval_until_done_then_result() -> None:
    pytest.skip(TODO)


def test_same_key_and_body_replays_response_without_new_llm_call() -> None:
    """`llm.calls` stays at 1 after the retry."""
    pytest.skip(TODO)


def test_same_key_with_different_body_is_422() -> None:
    pytest.skip(TODO)


def test_missing_idempotency_key_is_422() -> None:
    pytest.skip(TODO)


def test_completed_job_delivers_a_signed_webhook() -> None:
    """`create_app(store, llm, WebhookTarget(url, secret, fake_sender))`; `verify` accepts it."""
    pytest.skip(TODO)


def test_webhook_signature_roundtrip() -> None:
    pytest.skip(TODO)


def test_webhook_rejects_tampered_body_and_old_timestamp() -> None:
    pytest.skip(TODO)


def test_webhook_delivery_retries_with_backoff_then_gives_up() -> None:
    pytest.skip(TODO)


def test_webhook_redelivery_is_handled_once_per_event_id() -> None:
    pytest.skip(TODO)


def test_deprecated_version_sends_deprecation_and_sunset_headers() -> None:
    pytest.skip(TODO)
