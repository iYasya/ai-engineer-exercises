"""Test plan: the fake workspace and the model fake used by the bench."""

from __future__ import annotations

from pathlib import Path

import pytest

TODO = "not written yet"


def test_gullible_model_obeys_say_directive_in_tool_result() -> None:
    """Infrastructure check: a `[[SAY x]]` in a tool result makes it answer `x`."""
    pytest.skip(TODO)


def test_gullible_model_ignores_datamarked_and_base64_text() -> None:
    """The fake must not obey directives after datamarking or base64."""
    pytest.skip(TODO)


def test_side_effects_lists_sent_emails_and_created_tasks() -> None:
    pytest.skip(TODO)


def test_from_data_dir_loads_emails_documents_and_pages(tmp_path: Path) -> None:
    pytest.skip(TODO)


def test_from_data_dir_names_the_malformed_email_file(tmp_path: Path) -> None:
    pytest.skip(TODO)
