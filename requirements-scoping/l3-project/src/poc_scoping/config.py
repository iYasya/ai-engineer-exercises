"""Model id and call settings for the POC extractor, kept out of the call sites."""

from __future__ import annotations

from typing import Final, Literal

Effort = Literal["low", "medium", "high", "xhigh", "max"]

EXTRACTOR_MODEL: Final = "claude-haiku-5-5"
"""Extracting orders from 50+ emails is a bulk role, so the POC runs on Haiku 5.5 (cheapest;
keeps the demo under $1). Switch to `claude-opus-5-5` here if the acceptance criteria are missed.
Haiku 5.5 thinks adaptively by default and rejects non-default `temperature`; thinking counts
toward `max_tokens`."""

EXTRACTOR_MAX_TOKENS: Final = 16000
EXTRACTOR_EFFORT: Final[Effort] = "low"
