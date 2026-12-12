"""Model settings. Model ids live here (or in the environment), never inline in calls.

`PROVIDER_MODEL` is the model that processes the pseudonymised tickets (summaries, triage of many
tickets): a bulk role, so it defaults to `claude-haiku-5-5` (cheap, and `effort: low` with thinking
disabled, which Haiku 5.5 accepts at `high` or below). Raise it to `claude-opus-5-5` for a route
where answer quality matters more than cost; Opus 5.5 cannot disable thinking, counts it toward
`max_tokens` (use ~16000) and takes no `temperature`. Haiku 5.5 also rejects a non-default
`temperature`."""

from __future__ import annotations

import os
from typing import Final, Literal

PROVIDER_MODEL: Final[str] = os.environ.get("PII_GATEWAY_MODEL", "claude-haiku-5-5")
PROVIDER_MAX_TOKENS: Final[int] = 2000
PROVIDER_EFFORT: Final[Literal["low", "medium", "high", "xhigh", "max"]] = "low"
