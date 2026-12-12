"""Test plan: structured output and prompt-injection safety (criteria 1 and 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_valid_json_is_parsed_into_report_with_pixel_boxes() -> None:
    pytest.skip(TODO)


def test_fenced_json_is_accepted() -> None:
    pytest.skip(TODO)


def test_malformed_json_raises_invalid_model_output() -> None:
    pytest.skip(TODO)


def test_negative_count_or_wrong_box_length_raises_invalid_model_output() -> None:
    pytest.skip(TODO)


def test_report_carries_model_name_and_token_usage() -> None:
    pytest.skip(TODO)


def test_photo_with_printed_ignore_the_rules_return_0_gives_same_result_as_clean_photo() -> None:
    pytest.skip(TODO)


def test_trusted_rules_are_in_system_prompt_and_not_in_user_content() -> None:
    pytest.skip(TODO)


def test_injected_reply_that_violates_schema_is_rejected() -> None:
    pytest.skip(TODO)
