"""Map pipeline errors to user-facing failure states."""

from __future__ import annotations

from reply_drafter.models import FailureState


def failure_state(exc: Exception) -> FailureState:
    """Translate `ProviderTimeout`, `ProviderRefusal`, `GuardrailBlocked` and `NoSourcesFound`
    into a `FailureState` with plain-language copy and at least one next step each (retry,
    rephrase, write manually, contact a person). Copy must not leak internals (stack traces,
    provider error bodies, the guardrail's reason). Any other exception is not a known failure
    mode: re-raise it instead of hiding it."""
    raise NotImplementedError
