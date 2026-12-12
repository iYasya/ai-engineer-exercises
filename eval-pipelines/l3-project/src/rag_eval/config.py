"""Model ids and call settings live here, never inline in calls.

The LLM judge scores faithfulness and answer relevance for every answerable case on every run
(smoke on PRs, full set nightly), so it is a bulk role and defaults to `claude-haiku-5-5`.
Override with `JUDGE_MODEL`. The RAG answer model belongs to the pipeline under test (the
retrieval-quality project), not to this package. Haiku 5.5 rejects non-default `temperature`;
thinking is adaptive and counts toward `max_tokens`. If you judge with `claude-opus-5-5`:
thinking cannot be disabled, use `max_tokens` around 16000 and set `effort` explicitly.
"""

from __future__ import annotations

import os

DEFAULT_JUDGE_MODEL = "claude-haiku-5-5"
JUDGE_EFFORT = "low"
JUDGE_MAX_TOKENS = 16_000  # a cap, not a cost: also enough when the env override picks Opus 5.5


def judge_model() -> str:
    """The judge model id: `JUDGE_MODEL` or the Haiku default."""
    return os.environ.get("JUDGE_MODEL", DEFAULT_JUDGE_MODEL)
