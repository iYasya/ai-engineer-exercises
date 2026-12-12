"""Live check against the real Anthropic API; deselected by default (`-m live`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_real_model_streams_a_grounded_draft() -> None:
    """`AnthropicDraftModel` with a real `AsyncAnthropic()` in `DraftService`: sources, deltas,
    DoneEvent; then a second run closed after the first delta (Stop). Needs ANTHROPIC_API_KEY."""
    pytest.skip(TODO)
