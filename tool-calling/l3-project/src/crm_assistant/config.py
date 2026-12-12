"""Model settings. Ids live here (or in the environment), never inline in calls.

The assistant is the main agent role where quality matters, so the default is `claude-opus-5-5`.
Opus 5.5 always thinks, thinking counts toward `max_tokens`, the default effort is `medium`,
`temperature` is rejected, and a forced `tool_choice` (`any` / `tool`) returns a 400: send
`max_tokens` around 16000, set `effort` explicitly and leave `tool_choice` on `auto`.
"""

from __future__ import annotations

import os

MODEL = os.environ.get("CRM_ASSISTANT_MODEL", "claude-opus-5-5")
MAX_TOKENS = 16000
EFFORT = "medium"
