"""Operational helpers: queue metrics and the DLQ procedure."""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass

from event_ingestion.broker import Broker, Message


@dataclass(frozen=True)
class QueueSample:
    queue: str
    visible: int
    in_flight: int
    receive_age_seconds: float  # now - SentTimestamp of the last message received; 0.0 if none


def age_at_receive(message: Message, now: float) -> float:
    """`now - message.sent_timestamp` in seconds (never negative); `0.0` when the message has no
    `sent_timestamp`. This is how queue age is measured: SQS offers no age attribute."""
    raise NotImplementedError


async def collect_queue_metrics(
    broker: Broker, queues: list[str], receive_ages: Mapping[str, float]
) -> list[QueueSample]:
    """One sample per queue and per DLQ (`f"{queue}-dlq"`): depth and in-flight from
    `broker.queue_stats`, and `receive_age_seconds` from `receive_ages` (queue name to the age of
    the last received message, filled by the consumer; `0.0` when a queue has no entry)."""
    raise NotImplementedError


def to_prometheus_text(samples: list[QueueSample]) -> str:
    """Prometheus exposition format, one gauge per number, labeled `queue`. For example
    `queue_messages_visible{queue="parse"} 3` and `queue_receive_age_seconds{queue="parse"} 2.5`."""
    raise NotImplementedError


async def peek_dlq(broker: Broker, dlq: str, limit: int = 10) -> list[Message]:
    """Look at dead letters without losing them: receive and make them visible again at once
    (`change_visibility(..., 0)`)."""
    raise NotImplementedError


async def redrive_dlq(broker: Broker, dlq: str) -> int:
    """The documented procedure after a fix: move everything back to the source queue and
    return how many messages were moved."""
    raise NotImplementedError
