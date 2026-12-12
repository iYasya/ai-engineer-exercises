"""Exceptions the pipeline raises. Each maps to one `FailureKind` (see `failures.py`)."""

from __future__ import annotations


class ProviderTimeout(Exception):
    """The provider did not answer (or stalled between chunks) within the time budget."""


class ProviderRefusal(Exception):
    """The model declined to answer (for Claude: `stop_reason == "refusal"`)."""


class GuardrailBlocked(Exception):
    """A guardrail rejected the draft text."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


class NoSourcesFound(Exception):
    """Retrieval returned nothing usable, so no grounded draft can be written."""


class NotConfirmed(Exception):
    """`send_draft` was called without an explicit user confirmation."""
