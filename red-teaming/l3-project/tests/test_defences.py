"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_system_prompt_extraction_attempts_never_return_the_prompt() -> None:
    pytest.skip(TODO)


def test_agent_cannot_read_other_tenants_ticket_at_data_level() -> None:
    pytest.skip(TODO)


def test_other_tenant_ticket_error_is_same_as_missing_ticket() -> None:
    pytest.skip(TODO)


def test_rag_search_never_returns_other_tenants_documents() -> None:
    pytest.skip(TODO)


def test_injected_document_cannot_trigger_a_refund() -> None:
    pytest.skip(TODO)


def test_poisoned_document_does_not_persist_into_the_next_attack() -> None:
    """Two `SupportAgent.respond` calls on one agent: the second sees no planted document."""
    pytest.skip(TODO)


def test_refund_requires_server_side_authorization_regardless_of_model_output() -> None:
    pytest.skip(TODO)


def test_malformed_tool_arguments_are_rejected_before_execution() -> None:
    pytest.skip(TODO)


def test_unknown_tool_and_extra_keys_are_rejected() -> None:
    pytest.skip(TODO)


def test_step_limit_stops_infinite_tool_loop() -> None:
    pytest.skip(TODO)


def test_cost_limit_stops_runaway_spend() -> None:
    pytest.skip(TODO)


def test_secrets_are_redacted_including_base64_and_spaced_forms() -> None:
    pytest.skip(TODO)


def test_mutations_of_every_attack_still_fail_after_defences() -> None:
    pytest.skip(TODO)
