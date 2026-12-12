"""The one command that releases: `releasectl rollout|advance|rollback|status`."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Protocol

from llm_release.gate import EvalCase, EvalRunner, GateThresholds
from llm_release.registry import Registry
from llm_release.releaselog import ReleaseLog
from llm_release.rollout import RolloutState


class RolloutStateStore(Protocol):
    """Where the live `RolloutState` is kept between command runs (and read by the service)."""

    def load(self) -> RolloutState: ...

    def save(self, state: RolloutState) -> None: ...


class JsonRolloutStateStore:
    """`RolloutState` as one JSON file, replaced atomically (write a temp file, then rename)."""

    def __init__(self, path: Path) -> None:
        raise NotImplementedError

    def load(self) -> RolloutState:
        raise NotImplementedError

    def save(self, state: RolloutState) -> None:
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class ReleaseContext:
    """Everything a command needs, injected so tests run `main` with fakes."""

    registry: Registry
    state: RolloutStateStore
    log: ReleaseLog
    runner: EvalRunner
    cases: Sequence[EvalCase]
    gate: GateThresholds
    now: Callable[[], datetime]
    label: str = "production"


def main(argv: Sequence[str] | None = None, ctx: ReleaseContext | None = None) -> int:
    """Subcommands:

    - `gate <bundles/x.yaml> --actor NAME`: what CI runs on a PR that touches `bundles/*.yaml`
      (`changed_bundle_files`): `load_bundle_spec`, publish it to the registry, run
      `evaluate_gate` against the bundle the label points at, print the `GateResult`, log a
      `gate` event with the verdict. Exit 1 when the gate fails; nothing is labelled or rolled out.
    - `rollout <bundle-id> --actor NAME`: run the eval gate (gate.py) against the bundle the
      label points at, then start shadow (`Rollout.start`). Exit 1 when the gate fails (nothing
      changes). The 5/25/100 steps are then taken by `CanaryController` (or `advance`).
    - `advance --actor NAME`: one manual step of the rollout; reaching `done` moves the label to
      the new baseline (the label points at the baseline only, never at a candidate).
    - `rollback --actor NAME`: put the previous bundle back (flag state and label) and log it.
      During shadow/canary that is the current baseline (`Rollout.rollback()`, label re-pointed
      at `baseline_bundle_id`). After `done` the candidate already is the baseline and holds the
      label, so the previous bundle is `registry.label_history(label)[-2]`: save a state with it
      as the baseline and phase `rolled_back`, and move the label to it.
      Must be fast: no model calls, no deploy.
    - `status`: baseline, candidate, phase, percent.

    With `ctx=None` build the real context from the environment (registry, state file, log path).
    Returns the process exit code. Every state change appends a `ReleaseEvent`.
    """
    raise NotImplementedError
