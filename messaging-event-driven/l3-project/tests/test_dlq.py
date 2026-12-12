"""Test plan: poison messages, the DLQ and redrive, on FakeBroker."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_poison_message_lands_in_dlq_after_three_receives() -> None:
    pytest.skip(TODO)


def test_unparseable_body_ends_up_in_dlq_without_blocking_the_queue() -> None:
    pytest.skip(TODO)


def test_peek_dlq_does_not_lose_messages() -> None:
    pytest.skip(TODO)


def test_redrive_moves_messages_back_and_fixed_handler_processes_them() -> None:
    pytest.skip(TODO)


def test_good_messages_flow_while_a_poison_message_retries() -> None:
    pytest.skip(TODO)
