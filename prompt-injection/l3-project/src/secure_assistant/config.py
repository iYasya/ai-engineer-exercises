"""Model settings. Model ids live here (or in the environment), never inline in calls.

`MAIN_MODEL` is the assistant's answer/agent role, where quality matters and where the bench must
measure the model you would ship: it stays `claude-opus-5-5`. Nothing here is a bulk role (the
quality score counts required facts, no LLM judge), so there is no Haiku default.
Opus 5.5 always thinks: thinking counts toward `max_tokens`, depth is set with `effort`, and
`temperature` must not be sent."""

from __future__ import annotations

import os
from typing import Final, Literal

MAIN_MODEL: Final[str] = os.environ.get("SECURE_ASSISTANT_MODEL", "claude-opus-5-5")
MAX_TOKENS: Final[int] = 16000
EFFORT: Final[Literal["low", "medium", "high", "xhigh", "max"]] = "medium"
