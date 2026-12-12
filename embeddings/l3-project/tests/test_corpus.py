"""Test plan for `split_markdown_sections`: replace each `pytest.skip` with a real test.

Write a small Markdown file to `tmp_path`; no FastAPI checkout is needed for these tests.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_split_by_h2_gives_one_document_per_section() -> None:
    """Two `##` sections plus a non-blank intro give 3 documents; `###` stays inside its `##`
    section; a `##` inside a fenced code block does not start a section."""
    pytest.skip(TODO)


def test_section_ids_are_stable_and_unique() -> None:
    """Ids are `<file>#<heading>`, equal across two runs on the same file, and a repeated
    heading gets a numeric suffix so no two ids collide."""
    pytest.skip(TODO)


def test_missing_file_raises_file_not_found() -> None:
    pytest.skip(TODO)
