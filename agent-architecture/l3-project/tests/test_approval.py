"""Test plan, criterion 4: critical actions only after human approval."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_refund_request_pauses_awaiting_approval() -> None:
    pytest.skip(TODO)


def test_nothing_executed_while_awaiting_approval() -> None:
    pytest.skip(TODO)


def test_approved_refund_is_executed_once() -> None:
    pytest.skip(TODO)


def test_rejected_refund_ends_with_rejected_by_human_and_executes_nothing() -> None:
    pytest.skip(TODO)


def test_order_change_needs_approval_too() -> None:
    pytest.skip(TODO)


def test_resume_awaiting_approval_without_a_decision_is_an_error() -> None:
    pytest.skip(TODO)


def test_execute_action_refuses_an_unapproved_action() -> None:
    pytest.skip(TODO)


def test_approval_survives_a_process_restart() -> None:
    """Pause, rebuild the agent on the same store, then approve."""
    pytest.skip(TODO)
