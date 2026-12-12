"""Model ids and endpoints for the classifier rails. Nothing is hard-coded in the rail calls.

`CLASSIFIER_MODEL` is the LLM-classifier rail, a bulk, latency-bound role: it defaults to
`claude-haiku-5-5` (called with `effort: low` and thinking disabled, which Haiku 5.5 accepts at
`high` or below), not to the main model. The generation behind the middleware is the service's own
model and is not configured here. Haiku 5.5 rejects non-default `temperature`."""

from __future__ import annotations

import os
from typing import Final

CLASSIFIER_MODEL: Final[str] = os.environ.get("GUARDRAIL_CLASSIFIER_MODEL", "claude-haiku-5-5")
CLASSIFIER_MAX_TOKENS: Final[int] = 256
MODERATION_MODEL: Final[str] = os.environ.get(
    "GUARDRAIL_MODERATION_MODEL", "omni-moderation-latest"
)
MODERATION_URL: Final[str] = "https://api.openai.com/v1/moderations"
LLAMA_GUARD_MODEL: Final[str] = os.environ.get("GUARDRAIL_LLAMA_GUARD_MODEL", "llama-guard3")
OLLAMA_URL: Final[str] = os.environ.get("OLLAMA_URL", "http://localhost:11434")
