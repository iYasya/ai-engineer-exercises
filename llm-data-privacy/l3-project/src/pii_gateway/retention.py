"""Content retention: a daily job that drops old content but keeps metadata."""

from __future__ import annotations

from collections.abc import Awaitable, Callable
from dataclasses import dataclass
from datetime import datetime

from pii_gateway.stores import ContentPartitions, ConversationStore


@dataclass(frozen=True, slots=True)
class RetentionConfig:
    content_retention_days: int  # loaded from config/env, no default: the learner decides


@dataclass(frozen=True, slots=True)
class RetentionReport:
    contents_removed: int
    partitions_dropped: tuple[str, ...] = ()


def load_retention_config(env: dict[str, str]) -> RetentionConfig:
    """Read `CONTENT_RETENTION_DAYS` from `env`. `ValueError` if missing, non-integer or < 1."""
    raise NotImplementedError


async def run_retention(
    store: ConversationStore,
    now: datetime,
    config: RetentionConfig,
    partitions: ContentPartitions | None = None,
) -> RetentionReport:
    """One retention pass. `now` must be timezone-aware (UTC), naive raises `ValueError`.

    With `partitions`, first drop every content partition `partitions_to_drop` picks; then clear
    the content of the remaining rows older than the retention period via
    `store.clear_content_before`. Metadata (tokens, cost, `prompt_version`) is never removed.
    Idempotent: a second run removes nothing. A row exactly at the boundary is kept (define and
    test the boundary)."""
    raise NotImplementedError


async def run_daily(
    job: Callable[[datetime], Awaitable[RetentionReport]],
    *,
    clock: Callable[[], datetime],
    sleep: Callable[[float], Awaitable[None]],
    max_runs: int | None = None,
) -> list[RetentionReport]:
    """The daily job: call `job(clock())` once now, then once after every next 00:00 UTC, sleeping
    with `sleep` in between. A failing run is logged (no PII) and does not stop the loop. Stops
    after `max_runs` runs (tests); `None` runs forever. `clock` returns aware UTC datetimes."""
    raise NotImplementedError


def partitions_to_drop(partitions: list[str], now: datetime, config: RetentionConfig) -> list[str]:
    """Pick content partitions (named `conversation_contents_YYYY_MM`) whose whole month is older
    than the content retention period. Pure function. Unparseable names raise `ValueError`.

    Only the content table is partitioned, so dropping a partition keeps the metadata in
    `conversation_metadata` (see `db/schema.sql`). The job runs `DROP TABLE` per partition,
    never a mass `DELETE`.
    """
    raise NotImplementedError


def drop_partition_sql(partition: str) -> str:
    """`DROP TABLE` statement for one partition. The name is validated against the
    `conversation_contents_YYYY_MM` pattern first (`ValueError`), because it is interpolated."""
    raise NotImplementedError
