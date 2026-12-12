"""Rate limits and budgets that hold across gateway replicas.

All shared state lives behind `BucketStore` and `SpendStore`; no limit may be kept only in
process memory, or N replicas would allow N times the limit.
"""

from __future__ import annotations

from collections.abc import Mapping
from dataclasses import dataclass
from typing import Protocol

import redis.asyncio as redis

from team_gateway.clock import Clock
from team_gateway.keys import VirtualKey


class RateLimited(Exception):
    """RPM or TPM exceeded: HTTP 429 with a `Retry-After` header. Must not trigger fallback."""

    def __init__(self, key_id: str, window: str, retry_after_s: float) -> None:
        super().__init__(f"{key_id} exceeded {window}")
        self.key_id = key_id
        self.window = window  # "rpm" | "tpm"
        self.retry_after_s = retry_after_s


class BudgetExceeded(Exception):
    """`max_budget` for the current period is spent: HTTP 429 (or 402, your call; document it).

    `scope` is `"key:<key_id>"` or `"team:<team>"`, whichever budget tripped."""

    def __init__(self, scope: str, spent_usd: float, max_budget_usd: float) -> None:
        super().__init__(f"{scope} spent {spent_usd:.4f} of {max_budget_usd:.4f} USD")
        self.scope = scope
        self.spent_usd = spent_usd
        self.max_budget_usd = max_budget_usd


@dataclass(frozen=True, slots=True)
class TakeResult:
    allowed: bool
    retry_after_s: float  # 0 when allowed


class BucketStore(Protocol):
    """Atomic token-bucket operations on shared state (Redis in production)."""

    async def take(
        self, key: str, capacity: float, refill_per_s: float, cost: float, now: float
    ) -> TakeResult:
        """Refill by elapsed time, then take `cost` if available, in one atomic step.

        When the bucket lacks `cost`, take nothing and report how long until it would fit
        (`retry_after_s`). Unknown keys start full. `cost` larger than `capacity` can never
        succeed.
        """
        ...

    async def give_back(self, key: str, amount: float, capacity: float) -> None:
        """Return tokens (never above `capacity`), used when actual usage < reservation."""
        ...

    async def charge(
        self, key: str, amount: float, capacity: float, refill_per_s: float, now: float
    ) -> None:
        """Refill by elapsed time, then take `amount` unconditionally, in one atomic step: the
        bucket may go below zero, so an overrun (actual usage > reservation) is paid for by
        later requests instead of being forgotten."""
        ...


class InMemoryBucketStore:
    """Reference implementation of `BucketStore` for tests. You write it, then the Redis one."""

    async def take(
        self, key: str, capacity: float, refill_per_s: float, cost: float, now: float
    ) -> TakeResult:
        raise NotImplementedError

    async def give_back(self, key: str, amount: float, capacity: float) -> None:
        raise NotImplementedError

    async def charge(
        self, key: str, amount: float, capacity: float, refill_per_s: float, now: float
    ) -> None:
        raise NotImplementedError


# Lua source for `RedisBucketStore.take`: HMGET tokens/ts, refill, compare, HSET, EXPIRE, in one
# EVAL. Keep it a module constant so tests can assert it is loaded once (EVALSHA). `charge` and
# `give_back` need their own atomic scripts (or one script with a mode argument).
TAKE_LUA = """
-- TODO: KEYS[1] = bucket key; ARGV = capacity, refill_per_s, cost, now
-- return {allowed (0/1), retry_after_s}
"""


class RedisBucketStore:
    """`BucketStore` over `redis.asyncio.Redis` and `TAKE_LUA`. Integration-tested only."""

    def __init__(self, client: redis.Redis) -> None:
        self._client = client

    async def take(
        self, key: str, capacity: float, refill_per_s: float, cost: float, now: float
    ) -> TakeResult:
        raise NotImplementedError

    async def give_back(self, key: str, amount: float, capacity: float) -> None:
        raise NotImplementedError

    async def charge(
        self, key: str, amount: float, capacity: float, refill_per_s: float, now: float
    ) -> None:
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class Reservation:
    key_id: str
    reserved_tokens: int


class RateLimiter:
    """RPM + TPM per virtual key on top of a `BucketStore`."""

    def __init__(self, store: BucketStore, clock: Clock) -> None:
        self._store = store
        self._clock = clock

    async def reserve(
        self, key: VirtualKey, prompt_tokens_estimate: int, max_tokens: int
    ) -> Reservation:
        """Take 1 request from the RPM bucket and `estimate + max_tokens` from the TPM bucket.

        Raises `RateLimited` naming the window that tripped. If RPM passes and TPM fails the
        request token must be handed back: a rejected request costs nothing.
        """
        raise NotImplementedError

    async def settle(self, reservation: Reservation, key: VirtualKey, actual_tokens: int) -> None:
        """Reconcile with real usage: `give_back` `reserved - actual`, or `charge` the overrun
        `actual - reserved` (the TPM bucket may go negative).

        Call with `actual_tokens=0` when the upstream call failed.
        """
        raise NotImplementedError


class SpendStore(Protocol):
    """Spend per scope (`"key:<id>"` or `"team:<name>"`) for the current budget period, shared
    across replicas. The period is `floor(now / period_s)`; a new period starts at zero."""

    async def add(self, scope: str, amount_usd: float, period_s: int, now: float) -> float:
        """Atomically add to the scope's current period and return the new total."""
        ...

    async def total(self, scope: str, period_s: int, now: float) -> float: ...


class InMemorySpendStore:
    """Reference `SpendStore` for tests (one instance shared by all replicas). You write it."""

    async def add(self, scope: str, amount_usd: float, period_s: int, now: float) -> float:
        raise NotImplementedError

    async def total(self, scope: str, period_s: int, now: float) -> float:
        raise NotImplementedError


class RedisSpendStore:
    """`SpendStore` over Redis (`INCRBYFLOAT` on a per-period key with `EXPIRE`). Integration-tested
    only."""

    def __init__(self, client: redis.Redis) -> None:
        self._client = client

    async def add(self, scope: str, amount_usd: float, period_s: int, now: float) -> float:
        raise NotImplementedError

    async def total(self, scope: str, period_s: int, now: float) -> float:
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class TeamBudget:
    max_budget_usd: float
    budget_duration_s: int


class BudgetLedger:
    """Key budgets (`VirtualKey.limits`) and team budgets (shared by every key of the team)."""

    def __init__(
        self, store: SpendStore, clock: Clock, team_budgets: Mapping[str, TeamBudget]
    ) -> None:
        self._store = store
        self._clock = clock
        self._team_budgets = team_budgets

    async def check(self, key: VirtualKey) -> None:
        """Raise `BudgetExceeded` if the key's period spend reached `key.limits.max_budget_usd`
        or the team's period spend reached its `TeamBudget` (a team with no entry has no team
        budget)."""
        raise NotImplementedError

    async def record(self, key: VirtualKey, cost_usd: float) -> None:
        """Add the real cost of a finished call to the key and team scopes. Concurrent replicas
        must not lose updates."""
        raise NotImplementedError
