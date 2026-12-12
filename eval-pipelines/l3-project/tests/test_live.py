"""Real Anthropic calls: deselected by default. Run with `uv run pytest -m live`."""

import pytest

from tests.conftest import TODO

pytestmark = pytest.mark.live


def test_llm_judge_returns_scores_in_unit_interval() -> None:
    pytest.skip(TODO)


def test_llm_judge_version_changes_with_model() -> None:
    pytest.skip(TODO)
