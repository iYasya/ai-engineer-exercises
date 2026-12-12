"""Model ids, read once from the environment. Nothing else in the package spells a model id.

- `AGENT_MODEL` (`SUPPORT_AGENT_MODEL`, default `claude-opus-5-5`): the main answer role, where
  quality matters. On Opus 5.5 thinking cannot be disabled and counts toward `max_tokens` (leave
  room, ~16000, and steer with `effort`); do not send `temperature`.
- `CLASSIFIER_MODEL` (`SUPPORT_AGENT_CLASSIFIER_MODEL`, default `claude-haiku-5-5`): the bulk
  category classifier, cheap and fast.
"""

from __future__ import annotations

import os

AGENT_MODEL: str = os.environ.get("SUPPORT_AGENT_MODEL", "claude-opus-5-5")
CLASSIFIER_MODEL: str = os.environ.get("SUPPORT_AGENT_CLASSIFIER_MODEL", "claude-haiku-5-5")
