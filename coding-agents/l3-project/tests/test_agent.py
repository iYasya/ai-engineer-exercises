"""Test plan: the issue-to-PR flow (project criterion 1)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_options_set_cwd_model_budget_and_turn_limit() -> None:
    pytest.skip(TODO)


def test_options_preapprove_read_edit_bash_and_block_the_rest() -> None:
    pytest.skip(TODO)


def test_options_register_pre_tool_use_hook_and_can_use_tool() -> None:
    pytest.skip(TODO)


def test_options_never_use_bypass_permissions() -> None:
    pytest.skip(TODO)


def test_extract_result_reads_cost_and_turns_from_result_message() -> None:
    pytest.skip(TODO)


def test_extract_result_maps_max_turns_and_budget_subtypes() -> None:
    pytest.skip(TODO)


def test_extract_result_without_result_message_is_error_not_exception() -> None:
    pytest.skip(TODO)


def test_pr_description_is_the_last_assistant_text() -> None:
    pytest.skip(TODO)


def test_run_prompts_for_branch_agent_issue_number_and_commit() -> None:
    pytest.skip(TODO)


def test_run_reads_branch_and_commit_from_git_in_workdir() -> None:
    """`git init` a tiny repo in `tmp_path`; the scripted run leaves a commit on
    `agent/issue-7`."""
    pytest.skip(TODO)


def test_run_never_pushes() -> None:
    pytest.skip(TODO)


def test_run_enforces_timeout() -> None:
    pytest.skip(TODO)


def test_run_task_in_sandbox_copies_the_repo_and_uses_the_copy_as_workdir() -> None:
    """`run_task_in_sandbox` with `FakeSandbox`: the recorded workdir is the copy, not the repo."""
    pytest.skip(TODO)


def test_run_survives_result_error_raised_after_the_result_message() -> None:
    """`scripted_source(..., error=ResultError(...))` after an `error_max_turns` result."""
    pytest.skip(TODO)
