"""Model ids and call settings live here, never inline in calls.

Both LLM roles of this project are bulk roles: the classifier answers ~6,500 simulated requests
and the daily judge grades every sampled trace, so both default to `claude-haiku-5-5`
(about $0.10 / $0.50 per MTok; `claude-opus-5-5` at $4 / $20 would cost about 40x more).
Override with `CLASSIFIER_MODEL` and `JUDGE_MODEL`. Haiku 5.5 rejects non-default `temperature`;
its thinking is adaptive and counts toward `max_tokens`, so keep `effort` low and the limit
generous. With `claude-opus-5-5` thinking cannot be disabled: use `max_tokens` around 16000 and
set `effort` explicitly.
"""

from __future__ import annotations

import os

DEFAULT_CLASSIFIER_MODEL = "claude-haiku-5-5"
DEFAULT_JUDGE_MODEL = "claude-haiku-5-5"
LLM_EFFORT = "low"
LLM_MAX_TOKENS = 16_000  # a cap, not a cost: also enough when an env override picks Opus 5.5


def classifier_model() -> str:
    """Model of the feature under evaluation: `CLASSIFIER_MODEL` or the Haiku default."""
    return os.environ.get("CLASSIFIER_MODEL", DEFAULT_CLASSIFIER_MODEL)


def judge_model() -> str:
    """Model of the online judge: `JUDGE_MODEL` or the Haiku default."""
    return os.environ.get("JUDGE_MODEL", DEFAULT_JUDGE_MODEL)
