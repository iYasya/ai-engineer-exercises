"""Canary rollout 5 -> 25 -> 100 with sticky assignment through an OpenFeature flag."""

from __future__ import annotations

from typing import Final, Literal

from openfeature.client import OpenFeatureClient
from openfeature.provider.in_memory_provider import FlagStorage

from llm_release.models import Frozen

STAGES: Final = (5, 25, 100)
FLAG_KEY: Final = "ticket-reply-bundle"

Phase = Literal["idle", "shadow", "canary", "done", "rolled_back"]


class RolloutState(Frozen):
    """The whole rollout as data, so one object describes (and can restore) what is live."""

    baseline_bundle_id: str
    candidate_bundle_id: str | None = None
    phase: Phase = "idle"
    percent: int = 0
    salt: str = "ticket-reply"


def bucket(user_id: str, salt: str) -> int:
    """Stable bucket 0..99 from a hash (sha256, NOT Python's `hash()`, which is salted per
    process). The same (user_id, salt) gives the same bucket forever."""
    raise NotImplementedError


def build_flags(state: RolloutState) -> FlagStorage:
    """Flag storage for OpenFeature's `InMemoryProvider` (the local provider).

    The flag resolves to the candidate bundle id when `bucket(targeting_key, salt) < percent`,
    else to the baseline id. Users in a lower stage stay in at higher stages (5% is a subset of
    25%), which falls out of comparing the same bucket to a larger percent.
    Use an `InMemoryFlag` with a `context_evaluator`.
    """
    raise NotImplementedError


class Rollout:
    """Owns the `RolloutState` and the OpenFeature client built from it.

    `assign(user_id)` returns the bundle id for that user through the flag (not by calling
    `bucket` directly). Any state change re-registers the flags so a running service picks it up
    without a deploy.
    """

    def __init__(self, state: RolloutState, client: OpenFeatureClient | None = None) -> None:
        raise NotImplementedError

    @property
    def state(self) -> RolloutState:
        raise NotImplementedError

    def assign(self, user_id: str) -> str:
        raise NotImplementedError

    def reload(self, state: RolloutState) -> None:
        """Replace the state with one read from the `RolloutStateStore` (written by `releasectl`
        in another process) and re-register the flags. A running service calls it on a short
        poll (a few seconds), which is how a CLI rollback reaches every replica in well under a
        minute without a restart. Reloading an equal state changes nothing."""
        raise NotImplementedError

    def start(self, candidate_bundle_id: str) -> None:
        """idle -> shadow (percent 0). Raises if a rollout is already running."""
        raise NotImplementedError

    def advance(self) -> RolloutState:
        """shadow -> 5 -> 25 -> 100 -> done. At 100 the candidate becomes the new baseline.
        Raises on `idle`, `done` and `rolled_back`."""
        raise NotImplementedError

    def rollback(self) -> RolloutState:
        """Back to the baseline, phase `rolled_back`, percent 0. Idempotent."""
        raise NotImplementedError
