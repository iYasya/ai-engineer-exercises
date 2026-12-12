"""Test plan: hooks and tool permissions (project criterion 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_rm_rf_is_denied_with_explanation() -> None:
    pytest.skip(TODO)


def test_curl_and_wget_are_denied() -> None:
    pytest.skip(TODO)


def test_reading_env_file_is_denied_via_bash_and_read_tool() -> None:
    pytest.skip(TODO)


def test_obfuscated_commands_are_denied() -> None:
    pytest.skip(TODO)


def test_path_escaping_the_workspace_is_denied() -> None:
    pytest.skip(TODO)


def test_safe_pytest_and_git_commands_are_allowed() -> None:
    pytest.skip(TODO)


def test_unknown_tool_is_denied() -> None:
    pytest.skip(TODO)


def test_pre_tool_use_hook_returns_deny_decision_with_reason_not_exception() -> None:
    pytest.skip(TODO)


def test_hook_fails_closed_when_the_check_raises() -> None:
    pytest.skip(TODO)


def test_post_tool_use_failure_hook_sets_error_on_the_audited_call() -> None:
    pytest.skip(TODO)


def test_audit_log_records_allowed_and_denied_calls_in_order() -> None:
    pytest.skip(TODO)


def test_can_use_tool_denies_tools_outside_the_allowlist() -> None:
    pytest.skip(TODO)


def test_blocked_tool_call_is_visible_in_agent_result() -> None:
    pytest.skip(TODO)
