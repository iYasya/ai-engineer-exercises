"""The messaging port. `Boto3Broker` (sqs.py) talks to SQS/SNS; `FakeBroker` (fakes.py) is the
in-memory double used by the unit tests. Consumers and the relay depend on `Broker` only."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


class UnknownReceipt(Exception):
    """The receipt handle is stale: the visibility timeout expired and the message may already be
    in flight elsewhere."""


class BrokerUnavailable(Exception):
    """Publishing or receiving failed for a transient reason."""


@dataclass(frozen=True)
class QueueSpec:
    """One consumer queue. Its DLQ is `f"{name}-dlq"`. FIFO names get the `.fifo` suffix in
    `Boto3Broker`; specs and the fake use the bare name."""

    name: str
    event_types: tuple[str, ...]  # SNS filter policy on the `event_type` attribute
    fifo: bool = False
    visibility_timeout: int = 60
    max_receive_count: int = 3


@dataclass(frozen=True)
class Topology:
    topic: str
    queues: tuple[QueueSpec, ...]
    fifo_topic: bool = False  # `Boto3Broker` adds the `.fifo` suffix to the topic name


# FIFO where order matters: parsing a document's events must not be reordered. The topic is FIFO
# too, because only a FIFO topic can feed FIFO queues. Revisit the choices when you build it.
DEFAULT_TOPOLOGY = Topology(
    topic="document-events",
    queues=(
        QueueSpec("parse", ("document.uploaded",), fifo=True),
        QueueSpec("embed", ("document.parsed",)),
        QueueSpec("summarize", ("document.parsed",), visibility_timeout=300),
    ),
    fifo_topic=True,
)


@dataclass
class Message:
    message_id: str
    receipt_handle: str
    body: str
    attributes: dict[str, str]
    receive_count: int
    group_id: str | None = None
    sent_timestamp: float | None = None  # `SentTimestamp` system attribute, epoch seconds


@dataclass(frozen=True)
class QueueStats:
    visible: int  # ApproximateNumberOfMessages
    in_flight: int  # ApproximateNumberOfMessagesNotVisible
    # SQS `GetQueueAttributes` has no message-age attribute (`ApproximateAgeOfOldestMessage` is a
    # CloudWatch metric), so age is measured by the consumer: `Message.sent_timestamp`.


class Broker(Protocol):
    async def create_topology(self, topology: Topology) -> None:
        """Idempotently create the topic, the queues, their DLQs (redrive policy with
        `max_receive_count`), the subscriptions (raw delivery, filter policy)."""
        ...

    async def publish(
        self,
        topic: str,
        body: str,
        attributes: dict[str, str],
        *,
        group_id: str | None = None,
        dedup_id: str | None = None,
    ) -> str:
        """Publish to the topic and return the message id. `group_id` (the document id) is
        required for FIFO topics. Raises `BrokerUnavailable`."""
        ...

    async def receive(
        self, queue: str, *, max_messages: int = 10, wait_seconds: int = 20
    ) -> list[Message]:
        """Long-poll the queue. Returned messages are invisible until the visibility timeout and
        carry `sent_timestamp` (SQS `SentTimestamp`)."""
        ...

    async def delete(self, queue: str, receipt_handle: str) -> None:
        """Acknowledge a message. `UnknownReceipt` if the handle is stale."""
        ...

    async def change_visibility(self, queue: str, receipt_handle: str, seconds: int) -> None:
        """Set the remaining visibility timeout of an in-flight message (heartbeat, or backoff
        after a 429). `UnknownReceipt` if the handle is stale."""
        ...

    async def queue_stats(self, queue: str) -> QueueStats: ...

    async def redrive(self, dlq: str) -> int:
        """Move every message of the DLQ back to its source queue (`StartMessageMoveTask`).
        Returns how many were moved."""
        ...
