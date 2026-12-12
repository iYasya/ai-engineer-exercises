"""Test infrastructure that already works: a virtual clock, an in-memory broker with SQS/SNS
semantics (visibility timeout, DLQ after `max_receive_count`, FIFO groups, dedup, filter
policies, redrive) and in-memory stores. Unit tests of consumers and the relay run on these
without LocalStack. Extend them if your tests need more; the real behavior is checked by the
`integration` tests."""

from __future__ import annotations

import asyncio
import itertools
from collections.abc import Awaitable, Callable
from dataclasses import dataclass, field

from event_ingestion.broker import (
    BrokerUnavailable,
    Message,
    QueueSpec,
    QueueStats,
    Topology,
    UnknownReceipt,
)
from event_ingestion.events import DocumentEvent
from event_ingestion.models import Document, OutboxRow

DEDUP_WINDOW = 300.0


class FakeClock:
    def __init__(self, start: float = 1000.0) -> None:
        self._now = start

    def now(self) -> float:
        return self._now

    def advance(self, seconds: float) -> None:
        self._now += seconds


@dataclass
class _Stored:
    message_id: str
    body: str
    attributes: dict[str, str]
    group_id: str | None
    sent_at: float
    receive_count: int = 0
    visible_at: float = 0.0
    receipt: str | None = None


@dataclass
class _Queue:
    spec: QueueSpec
    messages: list[_Stored] = field(default_factory=list)
    dedup: dict[str, float] = field(default_factory=dict)


class FakeBroker:
    """Implements `Broker`. `receive` never blocks (`wait_seconds` is ignored): time moves only
    through `clock.advance`. Fault hooks: `fail_next_publish(n)`."""

    def __init__(self, clock: FakeClock | None = None) -> None:
        self.clock = clock or FakeClock()
        self._queues: dict[str, _Queue] = {}
        self._topics: dict[str, list[str]] = {}
        self._ids = itertools.count(1)
        self._publish_failures = 0
        self.published: list[tuple[str, str, dict[str, str]]] = []  # (topic, body, attributes)

    def fail_next_publish(self, n: int = 1) -> None:
        self._publish_failures = n

    def _queue(self, name: str) -> _Queue:
        return self._queues[name]

    async def create_topology(self, topology: Topology) -> None:
        self._topics.setdefault(topology.topic, [])
        for spec in topology.queues:
            dlq = QueueSpec(f"{spec.name}-dlq", (), fifo=spec.fifo)
            self._queues.setdefault(dlq.name, _Queue(dlq))
            self._queues.setdefault(spec.name, _Queue(spec))
            if spec.name not in self._topics[topology.topic]:
                self._topics[topology.topic].append(spec.name)

    async def publish(
        self,
        topic: str,
        body: str,
        attributes: dict[str, str],
        *,
        group_id: str | None = None,
        dedup_id: str | None = None,
    ) -> str:
        if self._publish_failures > 0:
            self._publish_failures -= 1
            raise BrokerUnavailable("fake publish failure")
        now = self.clock.now()
        message_id = f"m{next(self._ids)}"
        self.published.append((topic, body, attributes))
        for name in self._topics[topic]:
            queue = self._queue(name)
            types = queue.spec.event_types
            if types and attributes.get("event_type") not in types:
                continue
            if queue.spec.fifo:
                if group_id is None:
                    raise ValueError("FIFO queue needs group_id")
                key = dedup_id or body  # content-based deduplication
                if now - queue.dedup.get(key, -DEDUP_WINDOW) < DEDUP_WINDOW:
                    continue
                queue.dedup[key] = now
            queue.messages.append(_Stored(message_id, body, dict(attributes), group_id, now))
        return message_id

    def _is_in_flight(self, m: _Stored) -> bool:
        return m.receipt is not None and m.visible_at > self.clock.now()

    async def receive(
        self, queue: str, *, max_messages: int = 10, wait_seconds: int = 20
    ) -> list[Message]:
        q = self._queue(queue)
        now = self.clock.now()
        blocked = {m.group_id for m in q.messages if q.spec.fifo and self._is_in_flight(m)}
        taken: list[Message] = []
        for m in list(q.messages):
            if len(taken) >= max_messages:
                break
            if m.visible_at > now or (q.spec.fifo and m.group_id in blocked):
                continue
            dlq = self._queues.get(f"{queue}-dlq")  # a DLQ itself has no redrive policy
            if dlq is not None and m.receive_count >= q.spec.max_receive_count:
                q.messages.remove(m)
                dlq.messages.append(m)
                m.visible_at, m.receipt = 0.0, None
                continue
            m.receive_count += 1
            m.receipt = f"r{next(self._ids)}"
            m.visible_at = now + q.spec.visibility_timeout
            taken.append(
                Message(
                    m.message_id,
                    m.receipt,
                    m.body,
                    dict(m.attributes),
                    m.receive_count,
                    m.group_id,
                    m.sent_at,
                )
            )
        return taken

    def _in_flight(self, queue: str, receipt: str) -> _Stored:
        for m in self._queue(queue).messages:
            if m.receipt == receipt and self._is_in_flight(m):
                return m
        raise UnknownReceipt(receipt)

    async def delete(self, queue: str, receipt_handle: str) -> None:
        self._queue(queue).messages.remove(self._in_flight(queue, receipt_handle))

    async def change_visibility(self, queue: str, receipt_handle: str, seconds: int) -> None:
        self._in_flight(queue, receipt_handle).visible_at = self.clock.now() + seconds

    async def queue_stats(self, queue: str) -> QueueStats:
        q = self._queue(queue)
        in_flight = sum(1 for m in q.messages if self._is_in_flight(m))
        return QueueStats(len(q.messages) - in_flight, in_flight)

    async def redrive(self, dlq: str) -> int:
        source = self._queue(dlq.removesuffix("-dlq"))
        moved = self._queue(dlq).messages
        for m in moved:
            m.receive_count, m.visible_at, m.receipt = 0, 0.0, None
        source.messages.extend(moved)
        count = len(moved)
        self._queues[dlq].messages = []
        return count


class InMemoryRepository:
    """Implements `DocumentRepository`. `save_with_outbox` is atomic: if `fail_save` is set
    it raises and neither the document nor the outbox row is stored."""

    def __init__(self) -> None:
        self.documents: dict[str, Document] = {}
        self.outbox: list[OutboxRow] = []
        self.fail_save = False
        self._ids = itertools.count(1)

    async def save_with_outbox(self, document: Document, event: DocumentEvent) -> None:
        if self.fail_save:
            raise RuntimeError("simulated rollback")
        self.documents[document.id] = document
        self.outbox.append(OutboxRow(next(self._ids), event, sent=False))

    async def claim_unsent(self, limit: int) -> list[OutboxRow]:
        return [r for r in self.outbox if not r.sent][:limit]

    async def mark_sent(self, row_ids: list[int]) -> None:
        for row in self.outbox:
            if row.id in row_ids:
                row.sent = True


class InMemoryProcessedEvents:
    """Implements `ProcessedEvents`: records `(consumer, event_id)` only if the effect succeeded.
    A per-key lock plays the unique constraint: a concurrent duplicate waits for the first one and
    then returns False, or runs the effect itself if the first one failed."""

    def __init__(self) -> None:
        self.seen: set[tuple[str, str]] = set()
        self._locks: dict[tuple[str, str], asyncio.Lock] = {}

    async def apply_once(
        self, consumer: str, event_id: str, effect: Callable[[], Awaitable[None]]
    ) -> bool:
        key = (consumer, event_id)
        async with self._locks.setdefault(key, asyncio.Lock()):
            if key in self.seen:
                return False
            await effect()
            self.seen.add(key)
            return True
