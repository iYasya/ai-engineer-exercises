"""Weekly scorecard with guardrail thresholds, owners and alerting."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import date
from typing import Literal, Protocol

from ai_metrics.models import MetricDefinition


@dataclass(frozen=True)
class Threshold:
    metric: str
    limit: float
    direction: Literal["max", "min"]  # "max": breach when value > limit; "min": when value < limit


@dataclass(frozen=True)
class MetricValue:
    definition: MetricDefinition
    value: float | None  # None: no data in the window


@dataclass(frozen=True)
class Breach:
    metric: str
    value: float
    threshold: Threshold
    owner: str


@dataclass(frozen=True)
class Scorecard:
    feature: str
    week_start: date
    values: list[MetricValue]
    breaches: list[Breach]


class Alerter(Protocol):
    def alert(self, breach: Breach) -> None: ...


class RecordingAlerter:
    """Test infrastructure: remembers alerts. Works as is."""

    def __init__(self) -> None:
        self.alerts: list[Breach] = []

    def alert(self, breach: Breach) -> None:
        self.alerts.append(breach)


def percentile(values: list[float], q: float) -> float | None:
    """Linear-interpolation percentile, `0 < q <= 100`; None for an empty list.

    Raises ValueError for `q` outside the range.
    """
    raise NotImplementedError


def build_scorecard(
    conn: sqlite3.Connection,
    *,
    feature: str,
    week_start: date,
    definitions: list[MetricDefinition],
    thresholds: list[Threshold],
) -> Scorecard:
    """Compute one value per definition for the 7 days from `week_start`, then evaluate guardrails.

    Values are computed by `definition.name` from a fixed set you implement, for example
    `task_time_saved` (outcome), `acceptance_rate` and `edit_share` (drivers), `complaint_rate`
    (complaints / traces), `guardrail_blocked_share` (`traces.blocked_by_guardrail`),
    `p95_latency_ms` and `cost_per_task_usd` (guardrails). A definition with an unknown name or a
    threshold naming an unknown metric raises ValueError.
    """
    raise NotImplementedError


def evaluate_thresholds(values: list[MetricValue], thresholds: list[Threshold]) -> list[Breach]:
    """Breaches among `values`. A value of None is not a breach (but must not hide one elsewhere).

    Equal to the limit is not a breach. The owner comes from the metric definition.
    """
    raise NotImplementedError


def alert_on_breaches(card: Scorecard, alerter: Alerter) -> int:
    """Send one alert per breach of a guardrail metric; return how many were sent.

    Breaches of non-guardrail metrics are reported in the scorecard but do not alert.
    """
    raise NotImplementedError
