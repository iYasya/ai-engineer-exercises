"""Test plan: the 4 failure modes, backend side (criterion 4).

The Playwright e2e test of each mode is outside the scaffold (see the README).
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


async def test_timeout_yields_error_state_with_retry_and_manual_path() -> None:
    """Script a `Pause` longer than `timeout_seconds`; the provider stream must be closed too."""
    pytest.skip(TODO)


async def test_provider_timeout_raised_by_the_model_yields_the_same_timeout_state() -> None:
    """Script `ProviderTimeout()` (what `AnthropicDraftModel` raises on an SDK timeout): same
    `FailureEvent` as a stall, draft FAILED, never an exception escaping the stream."""
    pytest.skip(TODO)


async def test_refusal_yields_error_state_with_rephrase_and_contact_person() -> None:
    """Script `ProviderRefusal()`."""
    pytest.skip(TODO)


async def test_guardrail_block_never_surfaces_as_a_finished_draft() -> None:
    """Use `blocked_terms`; no DoneEvent, draft FAILED."""
    pytest.skip(TODO)


async def test_empty_retrieval_yields_no_answer_without_calling_the_model() -> None:
    """`build_service(empty_kb=True)`; `model.started == 0`."""
    pytest.skip(TODO)


async def test_every_failure_state_has_a_next_step_and_non_empty_copy() -> None:
    pytest.skip(TODO)


async def test_failure_copy_does_not_leak_internal_reason() -> None:
    """Guardrail reason and exception text stay out of `message`."""
    pytest.skip(TODO)


async def test_failed_draft_can_still_be_written_manually_and_sent() -> None:
    """No dead end: take `draft_id` from the `FailureEvent`, `edit_draft`, then confirmed
    `send_draft`."""
    pytest.skip(TODO)


async def test_unknown_exception_is_not_swallowed() -> None:
    pytest.skip(TODO)


def test_failure_state_maps_each_known_exception() -> None:
    """Unit test of `failure_state`."""
    pytest.skip(TODO)
