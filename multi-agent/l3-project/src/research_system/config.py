"""Model ids, read once from the environment. Nothing else in the package spells a model id.

- `AGENT_MODEL` (`RESEARCH_AGENT_MODEL`, default `claude-opus-5-5`): the researcher, analyst,
  writer and the single-agent baseline, where quality matters. Opus 5.5: thinking cannot be
  disabled and counts toward `max_tokens` (~16000, steer with `effort`); no `temperature`.
- `SEARCH_MODEL` (`RESEARCH_SEARCH_MODEL`, default `claude-haiku-5-5`): the inner call of the
  `WebSearch` adapter (bulk, one call per query). Haiku 5.5 supports the web search tool.
"""

from __future__ import annotations

import os

AGENT_MODEL: str = os.environ.get("RESEARCH_AGENT_MODEL", "claude-opus-5-5")
SEARCH_MODEL: str = os.environ.get("RESEARCH_SEARCH_MODEL", "claude-haiku-5-5")
