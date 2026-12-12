"""Model ids and call settings, kept out of the call sites."""

from __future__ import annotations

from typing import Final, Literal

Effort = Literal["low", "medium", "high", "xhigh", "max"]

ANSWER_MODEL: Final = "claude-opus-5-5"
"""The claims-assistant answer is the main role, where quality matters: Opus 5.5. Thinking cannot
be disabled and counts toward `max_tokens`; send `output_config={"effort": ...}`, no
`temperature`."""

LOAD_TEST_MODEL: Final = "claude-haiku-5-5"
"""For the 300+ request load test the slice runs on Haiku 5.5 (a bulk role: cheap, fast). Say in
the README which model the measured p95 belongs to. Haiku 5.5 thinks adaptively by default and
rejects non-default `temperature`; thinking counts toward `max_tokens`."""

SYNTHETIC_MODEL: Final = "claude-haiku-5-5"
"""Generating the 20+ policy documents and 30+ claim cases is bulk work: Haiku 5.5."""

DEFAULT_MAX_TOKENS: Final = 16000
DEFAULT_EFFORT: Final[Effort] = "low"
