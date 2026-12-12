"""Model settings. Ids live here (or in the environment), never inline in calls.

The classifier and summariser are a bulk role (many tickets per eval run), so the default is
`claude-haiku-5-5`. Haiku 5.5 thinks adaptively, thinking counts toward `max_tokens`, its default
effort is `medium`, and non-default `temperature` is rejected: send a large `max_tokens` and
`effort: low` instead.
"""

from __future__ import annotations

import os

MODEL = os.environ.get("TRIAGE_MODEL", "claude-haiku-5-5")
MAX_TOKENS = 4000
EFFORT = "low"
