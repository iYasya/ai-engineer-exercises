"""Test plan: `TriageService` and the parsers with `FakeLLM`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_parse_triage_reads_category_tag() -> None:
    pytest.skip(TODO)


def test_parse_summary_requires_one_sentence() -> None:
    pytest.skip(TODO)


def test_max_tokens_stop_is_a_format_error() -> None:
    pytest.skip(TODO)


def test_parse_triage_rejects_unknown_category() -> None:
    pytest.skip(TODO)


def test_parse_triage_missing_tag_raises() -> None:
    pytest.skip(TODO)


def test_triage_returns_result_with_prompt_versions() -> None:
    pytest.skip(TODO)


def test_triage_logs_prompt_versions() -> None:
    pytest.skip(TODO)


def test_version_override_uses_that_template() -> None:
    pytest.skip(TODO)
