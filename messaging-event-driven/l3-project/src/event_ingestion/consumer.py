"""A generic SQS consumer: idempotent, heartbeating, rate-limit aware."""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Protocol

from event_ingestion.broker import Broker
from event_ingestion.events import DocumentEvent
from event_ingestion.models import ProcessedEvents


class RateLimited(Exception):
    """The LLM provider answered 429. Not a failure: the message goes back to the queue after a
    backoff, and its receive count must not exhaust the DLQ budget unfairly (decide how)."""

    def __init__(self, retry_after: float | None = None) -> None:
        super().__init__("rate limited")
        self.retry_after = retry_after


class Handler(Protocol):
    async def __call__(self, event: DocumentEvent) -> None:
        """The business effect. Raise `RateLimited` on 429; any other exception means failure."""
        ...


@dataclass(frozen=True)
class ConsumerConfig:
    queue: str
    name: str  # key in `processed_events`
    max_messages: int = 10
    wait_seconds: int = 20
    concurrency: int = 4  # in-flight handlers per consumer, sized to the LLM rate limit
    heartbeat_interval: float = 10.0
    visibility_extension: int = 30  # each heartbeat sets the timeout to this many seconds
    backoff_base: float = 5.0
    backoff_cap: float = 900.0


class Consumer:
    def __init__(
        self,
        broker: Broker,
        config: ConsumerConfig,
        handler: Handler,
        processed: ProcessedEvents,
        receive_ages: dict[str, float] | None = None,
    ) -> None:
        self.broker = broker
        self.config = config
        self.handler = handler
        self.processed = processed
        self.receive_ages = receive_ages if receive_ages is not None else {}  # queue -> age

    async def run_once(self) -> int:
        """Receive one batch and handle it with at most `concurrency` handlers at a time. Per
        message: record `ops.age_at_receive` in `receive_ages[config.queue]`, parse the
        body and bind the trace id from the attributes; run the handler
        through `processed.apply_once` while a heartbeat extends the visibility; on success (or
        an already processed event) delete the message; on `RateLimited` set the visibility to a
        capped exponential backoff of the receive count (or `retry_after`) and do not delete; on
        another exception log with the trace id and leave the message for redelivery and the DLQ;
        a body that cannot be parsed is not retried by hand, it goes to the DLQ via redelivery.
        Returns the number of messages deleted."""
        raise NotImplementedError

    async def _heartbeat(self, receipt_handle: str) -> None:
        """Every `heartbeat_interval` seconds call `change_visibility(..., visibility_extension)`
        until cancelled. A stale receipt (`UnknownReceipt`) ends the heartbeat quietly: someone
        else owns the message now."""
        raise NotImplementedError

    async def run_forever(self, stop: asyncio.Event) -> None:
        """Loop `run_once` until `stop` is set; finish the in-flight batch before returning."""
        raise NotImplementedError
