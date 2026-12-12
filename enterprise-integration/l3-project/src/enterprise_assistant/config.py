"""Model ids, kept out of the call sites."""

from __future__ import annotations

from typing import Final, Literal

Effort = Literal["low", "medium", "high", "xhigh", "max"]

ANSWER_MODEL: Final = "claude-opus-5-5"
"""The knowledge-assistant answer is the main role, where quality matters: Opus 5.5. Thinking
cannot be disabled and counts toward `max_tokens` (use ~16000 plus `output_config` effort); no
`temperature`."""

BEDROCK_MODEL_ID: Final = "anthropic.claude-opus-5-5"
"""The same model under its Bedrock id (the `anthropic.` prefix), used on the private path."""

ANSWER_MAX_TOKENS: Final = 16000
"""Room for adaptive thinking plus the answer (thinking counts toward `max_tokens`)."""

ANSWER_EFFORT: Final[Effort] = "medium"
"""Sent as `output_config={"effort": ...}`; Opus 5.5 defaults to `medium` too, set it explicitly."""
