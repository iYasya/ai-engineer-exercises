"""Operational helpers: queue metrics and the DLQ procedure."""

from __future__ import annotations

from dataclasses import dataclass

from event_ingestion.broker import Broker, Message


@dataclass(frozen=True)
class QueueSample:
    queue: str
    visible: int
    in_flight: int
    oldest_age_seconds: float


async def collect_queue_metrics(broker: Broker, queues: list[str]) -> list[QueueSample]:
    """One sample per queue and per DLQ (`f"{queue}-dlq"`): the numbers autoscaling and alerts
    need (depth and age of the oldest message)."""
    raise NotImplementedError


def to_prometheus_text(samples: list[QueueSample]) -> str:
    """Prometheus exposition format, one gauge per number, labeled `queue`. For example
    `queue_messages_visible{queue="parse"} 3`."""
    raise NotImplementedError


async def peek_dlq(broker: Broker, dlq: str, limit: int = 10) -> list[Message]:
    """Look at dead letters without losing them: receive and make them visible again at once
    (`change_visibility(..., 0)`)."""
    raise NotImplementedError


async def redrive_dlq(broker: Broker, dlq: str) -> int:
    """The documented procedure after a fix: move everything back to the source queue and
    return how many messages were moved."""
    raise NotImplementedError
