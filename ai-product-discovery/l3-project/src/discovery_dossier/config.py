"""Model ids for the spike, in one place (never inline in calls).

Roles: the classifier under test is a bulk role, so the cheap model is the default
(`claude-haiku-5-5`); the strong model (`claude-opus-5-5`) is the second system of the spike, where
quality matters. Override either with the `CHEAP_MODEL` / `STRONG_MODEL` environment variables.
"""

from __future__ import annotations

import os

CHEAP_MODEL = os.environ.get("CHEAP_MODEL", "claude-haiku-5-5")
STRONG_MODEL = os.environ.get("STRONG_MODEL", "claude-opus-5-5")
