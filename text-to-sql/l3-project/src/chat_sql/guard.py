"""SQL guard on `sqlglot`. Implement `SqlGuard.check`."""

from __future__ import annotations

from collections.abc import Collection
from dataclasses import dataclass

# The Pagila tables the service may read: keep equal to the SELECT grants in
# `db/roles.sql`. `staff` (password hashes) and everything else stays outside.
ALLOWED_TABLES = (
    "customer",
    "rental",
    "payment",
    "film",
    "category",
    "film_category",
    "inventory",
)


class GuardViolation(Exception):
    """The SQL must not run. `reason` is a short machine-readable code, `message` is safe to
    show to the model for self-correction."""

    def __init__(self, reason: str, message: str) -> None:
        super().__init__(message)
        self.reason = reason
        self.message = message


@dataclass(frozen=True, slots=True)
class GuardResult:
    sql: str  # normalized, safe to execute, LIMIT enforced
    tables: frozenset[str]  # every real table referenced (CTE names excluded)
    limit_added: bool


class SqlGuard:
    def __init__(
        self,
        allowed_tables: Collection[str],
        *,
        default_limit: int = 100,
        max_limit: int = 1000,
        dialect: str = "postgres",
    ) -> None:
        self.allowed_tables = frozenset(t.lower() for t in allowed_tables)
        self.default_limit = default_limit
        self.max_limit = max_limit
        self.dialect = dialect

    def check(self, sql: str) -> GuardResult:
        """Parse `sql` with sqlglot and either return a `GuardResult` or raise `GuardViolation`.

        Rules: exactly one statement (no `;`-chained second one, no empty input); the root is a
        `SELECT` (or a set operation of SELECTs); no `INTO`, DDL, DML, `COPY`, `SET`, locking
        clauses, and no DML nested in a CTE; every table (including schema-qualified, quoted or
        mixed-case ones and tables inside subqueries and CTEs) is on the allow-list, which also
        rejects `pg_catalog` / `information_schema`; dangerous functions (`pg_sleep`,
        `pg_read_file`, `dblink`, ...) are rejected. A missing `LIMIT` is added with
        `default_limit`; an existing one above `max_limit` is lowered. Unparseable SQL raises a
        violation with reason `"parse_error"`."""
        raise NotImplementedError
