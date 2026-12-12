"""Signed webhooks (Standard Webhooks style): webhook-id, -timestamp, -signature."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass

Sender = Callable[[str, dict[str, str], bytes], Awaitable[int]]
"""`(url, headers, body) -> HTTP status`. Tests pass a fake; production uses an HTTP client."""


@dataclass(frozen=True, slots=True)
class WebhookTarget:
    """Where `job.completed` events go: the subscriber URL, the shared secret and the sender."""

    url: str
    secret: bytes
    sender: Sender


def sign(secret: bytes, event_id: str, timestamp: int, body: bytes) -> str:
    """`v1,<base64 HMAC-SHA256 of 'id.timestamp.body'>`."""
    raise NotImplementedError


def verify(
    secret: bytes,
    headers: dict[str, str],
    body: bytes,
    *,
    now: int,
    tolerance_seconds: int = 300,
) -> None:
    """Raise `InvalidArgumentError` on a bad signature or a timestamp older than the tolerance.
    Compare in constant time."""
    raise NotImplementedError


async def deliver(
    sender: Sender,
    url: str,
    secret: bytes,
    event_id: str,
    body: bytes,
    *,
    max_attempts: int = 5,
) -> bool:
    """POST the signed event. Retry non-2xx with exponential backoff (injectable sleep is yours to
    add). Return True once delivered, False after `max_attempts`."""
    raise NotImplementedError


class EventLog:
    """Receiver side: remember handled event ids so a redelivery is a no-op."""

    def handle_once(self, event_id: str, handler: Callable[[], None]) -> bool:
        """Run `handler` once per `event_id`; return False for a duplicate."""
        raise NotImplementedError
