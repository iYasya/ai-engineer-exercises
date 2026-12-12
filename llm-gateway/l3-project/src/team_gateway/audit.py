"""Audit log and usage/cost reporting. Metadata only: never prompt or completion content."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal, Protocol

from psycopg import AsyncConnection
from psycopg.rows import TupleRow
from pydantic import BaseModel


@dataclass(frozen=True, slots=True)
class AuditRecord:
    ts: float
    key_id: str
    team: str
    model: str  # public alias
    deployment_id: str | None  # None when rejected before routing
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float
    status: Literal["ok", "rate_limited", "budget_exceeded", "forbidden", "upstream_error"]
    latency_s: float
    gateway_overhead_s: float  # total time minus time spent waiting on the upstream


class AuditSink(Protocol):
    """Append-only (a PostgreSQL table in production)."""

    async def write(self, record: AuditRecord) -> None: ...

    async def read(
        self, since: float, until: float, key_id: str | None = None
    ) -> list[AuditRecord]: ...


class PostgresAuditSink:
    """`AuditSink` over a `psycopg` async connection (an append-only `audit_log` table, index on
    `ts`). Integration-tested only."""

    def __init__(self, conn: AsyncConnection[TupleRow]) -> None:
        self._conn = conn

    async def write(self, record: AuditRecord) -> None:
        raise NotImplementedError

    async def read(
        self, since: float, until: float, key_id: str | None = None
    ) -> list[AuditRecord]:
        raise NotImplementedError


class KeyUsage(BaseModel):
    key_id: str
    team: str
    requests: int
    ok_requests: int
    prompt_tokens: int
    completion_tokens: int
    cost_usd: float


async def usage_report(sink: AuditSink, since: float, until: float) -> list[KeyUsage]:
    """Aggregate audit records into one row per key, sorted by cost descending.

    Rejected requests count toward `requests` but add no tokens or cost.
    """
    raise NotImplementedError


def overhead_percentile(records: list[AuditRecord], q: float) -> float:
    """The `q`-quantile (0 < q <= 1) of `gateway_overhead_s` over `ok` records.

    Raises `ValueError` on no `ok` records. This feeds the documented p95 overhead.
    """
    raise NotImplementedError
