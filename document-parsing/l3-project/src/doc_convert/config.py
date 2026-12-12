"""Settings that are not code: model ids, vision call parameters and eval thresholds' location.

Model ids live here (overridable from the environment), never inline in a call.
"""

from __future__ import annotations

import os
from dataclasses import dataclass

# Vision parsing is a bulk role (up to one call per hard page, ~$0.5 for a full eval run), so it
# defaults to the cheap model. Opus 5.5 ($4/$20 per MTok, thinking cannot be turned off) would make
# the same run cost several times more; set DOC_CONVERT_VISION_MODEL to try it.
DEFAULT_VISION_MODEL = "claude-haiku-5-5"
VISION_MODEL_ENV = "DOC_CONVERT_VISION_MODEL"


@dataclass(frozen=True, slots=True)
class VisionSettings:
    """Parameters of the vision call.

    Haiku 5.5 and Opus 5.5 both reject non-default `temperature` (and `budget_tokens`); thinking
    is adaptive and counts toward `max_tokens`, so leave room above the page's Markdown; control
    depth with `effort` (`low` is enough for transcription).
    """

    model: str = DEFAULT_VISION_MODEL
    effort: str = "low"
    max_tokens: int = 16000


def vision_settings_from_env() -> VisionSettings:
    """`VisionSettings` with the model taken from `DOC_CONVERT_VISION_MODEL` when it is set."""
    return VisionSettings(model=os.environ.get(VISION_MODEL_ENV, DEFAULT_VISION_MODEL))
