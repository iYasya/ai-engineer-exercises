"""Model settings. Ids live here (or in the environment), never inline in calls.

The extractor is the main answer role where quality matters, so the default is `claude-opus-5-5`.
Opus 5.5 always thinks, thinking counts toward `max_tokens`, the default effort is `medium` and
`temperature` is rejected: send `max_tokens` around 16000 and set `effort` explicitly.
"""

from __future__ import annotations

import os

MODEL = os.environ.get("EXTRACTOR_MODEL", "claude-opus-5-5")
MAX_TOKENS = 16000
EFFORT = "medium"
