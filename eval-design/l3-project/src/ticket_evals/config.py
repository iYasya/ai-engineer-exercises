"""Model ids and call settings live here, never inline in calls.

The classifier under eval is a bulk role (one short label per ticket, run over 150+ cases and two
prompt versions), so it defaults to `claude-haiku-5-5`. Override with `TICKET_EVALS_MODEL` to
evaluate another model, e.g. `claude-opus-5-5` for the model side of the paired comparison.
Haiku 5.5 takes no non-default `temperature`; thinking is adaptive and counts toward `max_tokens`,
so keep `effort` low and `max_tokens` generous. Opus 5.5 also cannot disable thinking: use
`max_tokens` around 16000 and set `effort` explicitly.
"""

from __future__ import annotations

import os

DEFAULT_CLASSIFIER_MODEL = "claude-haiku-5-5"
CLASSIFIER_EFFORT = "low"
# A cap, not a cost: also enough when the env override picks Opus 5.5.
CLASSIFIER_MAX_TOKENS = 16_000


def classifier_model() -> str:
    """The model id for the classifier: `TICKET_EVALS_MODEL` or the Haiku default."""
    return os.environ.get("TICKET_EVALS_MODEL", DEFAULT_CLASSIFIER_MODEL)
