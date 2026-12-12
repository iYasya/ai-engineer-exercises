"""Test plan: call logging (use `caplog`)."""

from __future__ import annotations

import pytest

from tests.conftest import TODO


def test_redact_hides_secrets_at_any_depth_and_does_not_mutate_input() -> None:
    pytest.skip(TODO)


def test_every_tool_call_logs_user_tool_arguments_and_duration() -> None:
    pytest.skip(TODO)


def test_failed_call_is_logged_with_is_error() -> None:
    pytest.skip(TODO)


def test_logs_never_contain_the_bearer_token() -> None:
    """Search all captured records for the minted token string."""
    pytest.skip(TODO)
