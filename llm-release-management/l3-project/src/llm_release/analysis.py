"""Automated canary analysis: compare canary with baseline over a window, decide, roll back."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from datetime import datetime, timedelta
from typing import Literal, Protocol

from anthropic import AsyncAnthropic

from llm_release.models import JUDGE_MODEL, CallRecord, Frozen
from llm_release.registry import Registry
from llm_release.releaselog import ReleaseLog
from llm_release.rollout import Rollout


class WindowStats(Frozen):
    """Aggregates of one bundle's primary calls inside the window."""

    bundle_id: str
    n: int
    error_rate: float
    p95_latency_ms: float
    mean_cost_usd: float
    judge_pass_rate: float | None
    """None when no call in the window was judged."""


class Thresholds(Frozen):
    """The canary fails when it is worse than baseline by more than these margins. The defaults are
    the project's numbers: +2 pp errors, +20% p95 latency (ratio 1.2), +10% cost (ratio 1.1),
    -5 pp online-judge pass rate, and at least 200 requests per side."""

    max_error_rate_increase: float = 0.02
    max_p95_latency_ratio: float = 1.2
    max_cost_ratio: float = 1.1
    max_judge_pass_drop: float = 0.05
    min_samples: int = 200


class Decision(Frozen):
    verdict: Literal["promote", "hold", "rollback"]
    violations: list[str]
    """One human-readable line per crossed threshold, e.g. `judge pass rate 0.62 vs 0.91`."""


def window_stats(
    records: Sequence[CallRecord],
    bundle_id: str,
    start: datetime,
    end: datetime,
    role: Literal["primary", "shadow"] = "primary",
) -> WindowStats:
    """Stats of records with this `role` for `bundle_id` with `start <= started_at < end`.
    p95 uses the nearest-rank method. Raises ValueError when there are no records."""
    raise NotImplementedError


def decide(baseline: WindowStats, canary: WindowStats, thresholds: Thresholds) -> Decision:
    """`hold` when either side has fewer than `min_samples` (not enough evidence, never promote);
    `rollback` when any threshold is crossed (all violations listed); otherwise `promote`.
    Judge pass rate is compared only when both sides have it."""
    raise NotImplementedError


class RecordSource(Protocol):
    def records(self, start: datetime, end: datetime) -> list[CallRecord]: ...


class OnlineJudge(Protocol):
    """Scores a served reply; the verdict is written back into `CallRecord.judge_pass`."""

    async def judge(self, ticket_text: str, reply: str) -> bool: ...


class AnthropicJudge:
    """The real `OnlineJudge` (a bulk role, so the default model is `JUDGE_MODEL`, Haiku 5.5): one
    `client.messages.parse(model=model, max_tokens=max_tokens, output_config={"effort": effort},
    output_format=...)` call with a rubric and a pydantic verdict model. No `temperature` and no
    forced `tool_choice` (current models reject both); adaptive thinking stays on and counts
    toward `max_tokens`, so keep it large. Live-tested only; whoever samples served calls for
    judging writes the verdict into `judge_pass`."""

    def __init__(
        self,
        client: AsyncAnthropic,
        model: str = JUDGE_MODEL,
        *,
        effort: Literal["low", "medium", "high", "xhigh", "max"] = "low",
        max_tokens: int = 16000,
    ) -> None:
        raise NotImplementedError

    async def judge(self, ticket_text: str, reply: str) -> bool:
        raise NotImplementedError


class CanaryController:
    """One `tick()` = analyse the current window and act on the decision.

    What is compared depends on `rollout.state.phase`:
    - `shadow`: the candidate's `role="shadow"` records against the baseline's primary records
      (the candidate serves nobody yet); promote moves shadow -> 5%.
    - `canary`: primary records of both bundles.
    - `idle`, `done`, `rolled_back`: nothing to analyse; return `hold` and change nothing.
    A side with no records in the window is `hold` (not enough evidence), never an exception.

    - promote: `Rollout.advance()` and log it. When the advance reaches `done` (the candidate is
      now the baseline), move the registry label to it: the label only ever points at the
      bundle that is the baseline, never at a candidate in shadow or canary.
    - hold: do nothing.
    - rollback: `Rollout.rollback()` AND point the registry label at the baseline, log violations.
    No code deploy is involved in any branch.
    """

    def __init__(
        self,
        *,
        rollout: Rollout,
        records: RecordSource,
        registry: Registry,
        thresholds: Thresholds,
        window: timedelta,
        log: ReleaseLog,
        now: Callable[[], datetime],
        label: str = "production",
        actor: str = "canary-controller",
    ) -> None:
        """The window is `[now() - window, now())`; baseline and candidate ids come from
        `rollout.state`. On rollback `registry.set_label(label, rollout.state.baseline_bundle_id,
        actor)`: during shadow/canary the label still points at the baseline, so this re-asserts
        it (never `label_history(label)[-2]`, which would skip back past the baseline)."""
        raise NotImplementedError

    def tick(self) -> Decision:
        raise NotImplementedError
