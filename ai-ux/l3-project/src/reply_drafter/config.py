"""Model id for the draft assistant, in one place (never inline in calls).

The draft is the main answer role, where quality matters, so it stays on `claude-opus-5-5`.
Override with the `DRAFT_MODEL` environment variable.
"""

from __future__ import annotations

import os

DRAFT_MODEL = os.environ.get("DRAFT_MODEL", "claude-opus-5-5")
