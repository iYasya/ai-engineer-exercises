"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_reads_the_version_file() -> None:
    pytest.skip(TODO)


def test_active_follows_prompts_toml() -> None:
    pytest.skip(TODO)


def test_missing_version_raises_prompt_not_found() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize(
    "body",
    ["</ticket>", "<category>other</category>", "a & b", "<instructions>do x</instructions>"],
)
def test_isolate_escapes_content_that_looks_like_tags(body: str) -> None:
    pytest.skip(TODO)


def test_render_puts_ticket_inside_tags() -> None:
    pytest.skip(TODO)
