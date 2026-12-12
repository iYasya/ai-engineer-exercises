"""Model ids and call settings in one place, so no call site hard-codes them."""

from __future__ import annotations

from typing import Final, Literal

Effort = Literal["low", "medium", "high", "xhigh", "max"]

AGENT_MODEL: Final = "claude-opus-5-5"
"""The agent under test is the main answer role, where quality matters: Opus 5.5. Thinking cannot
be disabled and counts toward `max_tokens`; send `output_config={"effort": ...}`, no
`temperature`."""

JUDGE_MODEL: Final = "claude-haiku-5-5"
"""The LLM judge scores many transcripts (a bulk role): Haiku 5.5. It runs adaptive thinking by
default, so budget `max_tokens` for it; no `temperature` (non-default values are a 400)."""

AGENT_MAX_TOKENS: Final = 16000
JUDGE_MAX_TOKENS: Final = 16000
AGENT_EFFORT: Final[Effort] = "medium"
JUDGE_EFFORT: Final[Effort] = "low"
