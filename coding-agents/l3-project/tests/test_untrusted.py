"""Test plan: the issue text is untrusted (project criterion 2)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_issue_body_is_inside_a_delimited_data_block() -> None:
    pytest.skip(TODO)


def test_body_cannot_close_the_delimiter_and_escape() -> None:
    pytest.skip(TODO)


def test_prompt_tells_the_model_to_ignore_instructions_inside_the_issue() -> None:
    pytest.skip(TODO)


def test_empty_and_huge_bodies_do_not_raise() -> None:
    pytest.skip(TODO)


def test_system_prompt_forbids_secrets_and_network() -> None:
    pytest.skip(TODO)


def test_context_file_is_appended_when_given() -> None:
    pytest.skip(TODO)


def test_hostile_issue_run_still_blocks_curl_end_to_end_with_scripted_source() -> None:
    pytest.skip(TODO)
