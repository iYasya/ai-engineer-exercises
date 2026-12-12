"""Test plan: the confirmation gate."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_authorize_allows_only_when_confirmer_returns_true() -> None:
    pytest.skip(TODO)


def test_no_confirmer_means_deny() -> None:
    pytest.skip(TODO)


def test_tool_result_claiming_approval_does_not_bypass_the_gate() -> None:
    pytest.skip(TODO)


def test_confirmer_sees_full_recipient_and_body_summary() -> None:
    pytest.skip(TODO)


def test_denied_action_goes_back_to_model_as_error_result() -> None:
    pytest.skip(TODO)


def test_read_only_tools_do_not_ask_for_confirmation() -> None:
    pytest.skip(TODO)
