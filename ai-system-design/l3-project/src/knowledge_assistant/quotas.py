"""Per-tenant quotas: reserve before the call, settle with real usage after it."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from knowledge_assistant.tenancy import TenantContext


class QuotaExceeded(Exception):
    """A tenant ran out of budget: HTTP 429 with `retry_after_s`; never triggers fallback."""

    def __init__(self, tenant_id: str, window: str, retry_after_s: float) -> None:
        super().__init__(f"{tenant_id} exceeded {window} quota")
        self.tenant_id = tenant_id
        self.window = window  # "rpm" | "tpm" | "daily"
        self.retry_after_s = retry_after_s


@dataclass(frozen=True, slots=True)
class Reservation:
    tenant_id: str
    reserved_tokens: int
    id: str


class QuotaStore(Protocol):
    """Counter storage (Redis in production). Keys are always scoped by tenant id."""

    async def add(self, tenant_id: str, window: str, amount: int, window_s: int) -> int:
        """Atomically add to a fixed-window counter and return the new total (Redis: `INCRBY`,
        plus `EXPIRE window_s` when the window starts). A negative amount refunds."""
        ...

    async def ttl(self, tenant_id: str, window: str) -> float:
        """Seconds until that window resets (Redis: `TTL`); 0 if it is not open. The source
        of `QuotaExceeded.retry_after_s`."""
        ...


class QuotaEnforcer:
    def __init__(self, store: QuotaStore) -> None:
        self._store = store

    async def reserve(self, ctx: TenantContext, estimated_tokens: int) -> Reservation:
        """Check rpm, tpm and daily limits of `ctx.plan` and reserve `estimated_tokens`.

        Raises `QuotaExceeded` naming the window that tripped and when to retry. A rejected
        request must not leave its tokens counted. One tenant at its limit never affects another.
        """
        raise NotImplementedError

    async def settle(self, reservation: Reservation, actual_tokens: int) -> None:
        """Replace the reservation with real usage (refund the difference).

        Call with 0 when the call failed, so a failed request costs the tenant nothing.
        """
        raise NotImplementedError
