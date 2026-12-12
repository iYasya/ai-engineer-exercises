"""Test plan for transactions and concurrency (two sessions on the same database)."""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_session_scope_commits_on_success() -> None:
    pytest.skip(TODO)


def test_session_scope_rolls_back_and_reraises_on_exception() -> None:
    """Nothing written inside the failed block is visible from a second session."""
    pytest.skip(TODO)


def test_concurrent_mark_processed_serializes_with_for_update() -> None:
    """Two `mark_processed` calls via `asyncio.gather`: both apply, none is lost."""
    pytest.skip(TODO)


def test_mark_processed_unknown_id_raises_not_found() -> None:
    pytest.skip(TODO)
