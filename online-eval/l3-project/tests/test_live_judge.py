"""Live test plan: the real judge. Deselected by default; run with
`ANTHROPIC_API_KEY=... uv run pytest -m live`."""

from __future__ import annotations

import pytest

TODO = "not written yet"
pytestmark = pytest.mark.live


def test_judge_agrees_with_the_human_labelled_calibration_set() -> None:
    pytest.skip(TODO)
