"""Per-user and per-plan monthly budgets: soft limit (warn, then switch to a smaller model) and
hard limit (block with an upgrade offer)."""

from __future__ import annotations

import sqlite3
import threading
from collections.abc import Callable
from enum import StrEnum
from typing import Protocol

from pydantic import BaseModel


class BudgetAction(StrEnum):
    ALLOW = "allow"
    WARN = "warn"  # allowed, user is warned (>= warn_at of the limit)
    DEGRADE = "degrade"  # allowed on `fallback_model`
    BLOCK = "block"


class BudgetPolicy(BaseModel):
    """Limits of one plan. `monthly_limit_usd` is per user; `plan_monthly_limit_usd` caps the
    spend of all users of the plan together (None: no plan-wide cap)."""

    monthly_limit_usd: float
    plan_monthly_limit_usd: float | None = None
    warn_at: float = 0.8
    degrade_at: float = 0.8
    default_model: str
    fallback_model: str
    upgrade_offer: str


class BudgetDecision(BaseModel):
    action: BudgetAction
    model: str | None  # None when blocked
    spent_usd: float
    remaining_usd: float
    message: str | None = None  # warning text or the upgrade offer


class BudgetStore(Protocol):
    """Spend per (key, month); the key is a user id or a plan pool such as `plan:pro`.
    `add` must be atomic: concurrent requests must not lose spend."""

    def spent(self, user_id: str, month: str) -> float: ...

    def add(self, user_id: str, month: str, usd: float) -> float:
        """Add spend and return the new total."""
        ...


class InMemoryBudgetStore:
    """Working test double for `BudgetStore` (thread-safe)."""

    def __init__(self) -> None:
        self._spend: dict[tuple[str, str], float] = {}
        self._lock = threading.Lock()

    def spent(self, user_id: str, month: str) -> float:
        with self._lock:
            return self._spend.get((user_id, month), 0.0)

    def add(self, user_id: str, month: str, usd: float) -> float:
        with self._lock:
            total = self._spend.get((user_id, month), 0.0) + usd
            self._spend[(user_id, month)] = total
            return total


class SqliteBudgetStore:
    """Durable `BudgetStore` on a SQLite file (stdlib, no server)."""

    def __init__(self, path: str) -> None:
        """Open (or create) the database at `path` with a `spend(key, month, usd)` table whose
        primary key is (key, month)."""
        raise NotImplementedError

    def spent(self, user_id: str, month: str) -> float:
        """0.0 for a key with no spend in `month`."""
        raise NotImplementedError

    def add(self, user_id: str, month: str, usd: float) -> float:
        """Atomic across threads and across connections to the same file: one upsert
        (`INSERT ... ON CONFLICT DO UPDATE SET usd = usd + excluded.usd RETURNING usd`) inside
        a transaction."""
        raise NotImplementedError

    @property
    def connection(self) -> sqlite3.Connection:
        """The open connection (for tests and closing)."""
        raise NotImplementedError


class BudgetEnforcer:
    def __init__(
        self,
        store: BudgetStore,
        policies: dict[str, BudgetPolicy],
        *,
        month_of: Callable[[], str],
    ) -> None:
        """`policies` is keyed by plan name; `month_of` returns the current "YYYY-MM"."""
        raise NotImplementedError

    def decide(self, user_id: str, plan: str, *, estimated_cost_usd: float) -> BudgetDecision:
        """Decide before a call, checking the user's budget and the plan-wide budget (if set);
        the stricter of the two wins. Hard limit: spent + estimate > limit -> BLOCK with the
        upgrade offer. At or above `degrade_at` of the limit -> DEGRADE (fallback model, warning).
        At or above `warn_at` -> WARN (default model, warning). Otherwise ALLOW.
        Raises `KeyError` for an unknown plan. Boundaries (exactly 80%, exactly 100%) are yours
        to pin down in tests. `decide` reserves nothing: say in a test how far concurrent
        in-flight calls may overshoot the hard limit."""
        raise NotImplementedError

    def record(self, user_id: str, plan: str, *, actual_cost_usd: float) -> float:
        """Charge the real cost to the user and to the plan pool after the call and return the
        user's new monthly total. Resets at a new month because the store is keyed by month."""
        raise NotImplementedError
