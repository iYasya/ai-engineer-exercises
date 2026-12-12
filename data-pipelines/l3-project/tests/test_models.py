"""Test plan: the shared types."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_record_rejects_naive_updated_at_and_normalises_to_utc_day() -> None:
    """`23:30-02:00` on 1 March belongs to the 2 March partition."""
    pytest.skip(TODO)
