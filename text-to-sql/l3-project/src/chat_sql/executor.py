"""Run guarded SQL under a read-only role. Implement `ReadOnlyExecutor.run`."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from chat_sql.guard import SqlGuard


class SqlExecutionError(Exception):
    """PostgreSQL rejected or aborted the query. `pg_message` is the server's error text, which
    goes back to the model in the self-correction loop."""

    def __init__(self, pg_message: str, *, timed_out: bool = False) -> None:
        super().__init__(pg_message)
        self.pg_message = pg_message
        self.timed_out = timed_out


@dataclass(frozen=True, slots=True)
class QueryResult:
    columns: list[str]
    rows: list[tuple[Any, ...]]
    truncated: bool  # more rows than `max_rows` existed
    duration_ms: float


class ReadOnlyExecutor:
    def __init__(
        self,
        dsn: str,
        guard: SqlGuard,
        *,
        statement_timeout_ms: int = 5000,
        max_rows: int = 200,
    ) -> None:
        """`dsn` must connect as the `analyst_ro` role (see `db/roles.sql`). The executor does
        not rely on that alone: it also sets `statement_timeout` and a read-only transaction
        itself."""
        self.dsn = dsn
        self.guard = guard
        self.statement_timeout_ms = statement_timeout_ms
        self.max_rows = max_rows

    async def run(self, sql: str) -> QueryResult:
        """Guard first (a `GuardViolation` propagates and nothing reaches the database), then
        run inside a read-only transaction with `statement_timeout` set, fetch at most
        `max_rows` rows, and always roll back. Database errors, including the timeout, become
        `SqlExecutionError`."""
        raise NotImplementedError
