"""Live smoke run against the real providers; deselected by default (`-m live`, paid, a few cents).

Needs `ANTHROPIC_API_KEY`, `OPENAI_API_KEY` and `GATEWAY_OPENAI_MODEL` (the OpenAI model id).
Anthropic uses `DEFAULT_ANTHROPIC_MODEL` (`claude-haiku-5-5`): a smoke run needs no more.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_live_complete_and_stream_on_each_provider() -> None:
    """For each provider build a one-route `Gateway` with its real adapter and a `RecordingTracer`,
    send a tiny prompt (keep the default `max_tokens`, set `effort="low"`: Haiku 5.5 thinks by
    default and thinking counts toward `max_tokens`, so a tiny cap can leave no text) once with
    `complete` and once with `stream`, and check:
    non-empty text, usage > 0, the provider's request id, the final stream chunk has `done=True`,
    and one trace per call."""
    pytest.skip(TODO)
