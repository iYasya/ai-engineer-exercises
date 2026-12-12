"""Test plan: the one smoke test against the real Anthropic API (paid, about $0.1). Marker `live`,
deselected by default; run with `ANTHROPIC_API_KEY=... uv run pytest -m live`. Load tests and
rollouts never call the real API: they run with `LLM_PROVIDER=fake`."""

from __future__ import annotations

import pytest

TODO = "not written yet"
pytestmark = pytest.mark.live


def test_anthropic_streamer_smoke_streams_text_deltas_from_the_real_api() -> None:
    """`build_streamer` with `LLM_PROVIDER=anthropic` and a real key; one short prompt yields at
    least one non-empty text delta and no thinking text."""
    pytest.skip(TODO)
