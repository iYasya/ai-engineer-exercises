"""Model ids and call settings live here, never inline in calls.

The judge grades 150+ labelled answers, again after every prompt change and every bias
mitigation, so it is a bulk role and defaults to `claude-haiku-5-5`. Override with
`JUDGE_MODEL`. Haiku 5.5 rejects non-default `temperature`; its thinking is adaptive and counts
toward `max_tokens`, so keep `effort` low and the limit generous. If you try `claude-opus-5-5`
as the judge: thinking cannot be disabled, use `max_tokens` around 16000, set `effort`
explicitly and send no `temperature`.
"""

from __future__ import annotations

import os

DEFAULT_JUDGE_MODEL = "claude-haiku-5-5"
JUDGE_EFFORT = "low"
JUDGE_MAX_TOKENS = 16_000  # a cap, not a cost: also enough when the env override picks Opus 5.5


def judge_model() -> str:
    """The judge model id: `JUDGE_MODEL` or the Haiku default."""
    return os.environ.get("JUDGE_MODEL", DEFAULT_JUDGE_MODEL)
