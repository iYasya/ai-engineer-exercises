"""Model ids, read once from the environment. Nothing else in the package spells a model id.

- `CHAT_MODEL` (`TRAVEL_CHAT_MODEL`, default `claude-opus-5-5`): the assistant that answers the
  client, where quality matters. Opus 5.5: thinking cannot be disabled and counts toward
  `max_tokens` (~16000, steer with `effort`); no `temperature`.
- `SUMMARIZER_MODEL` (`TRAVEL_SUMMARIZER_MODEL`, default `claude-haiku-5-5`): the bulk roles, the
  running summary and the fact extraction. Haiku 5.5 takes `effort` (default `medium`) and rejects
  non-default `temperature`; thinking is adaptive and on by default.
"""

from __future__ import annotations

import os

CHAT_MODEL: str = os.environ.get("TRAVEL_CHAT_MODEL", "claude-opus-5-5")
SUMMARIZER_MODEL: str = os.environ.get("TRAVEL_SUMMARIZER_MODEL", "claude-haiku-5-5")
