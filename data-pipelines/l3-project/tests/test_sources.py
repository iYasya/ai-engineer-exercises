"""Test plan: sources that need no running service, so they stay in the default run."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_github_issues_source_follows_link_header_pagination() -> None:
    """Recorded issues pages (`tests/fixtures/`) behind an `httpx2.MockTransport`, no live API."""
    pytest.skip(TODO)
