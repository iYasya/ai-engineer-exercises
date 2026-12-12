"""A tiny SQLite warehouse for the SQL models, plus deterministic demo data.

SQLite keeps the tests free of Docker. Keep the SQL in `sql/` close to portable SQL so the same
models can later run on your real warehouse.
"""

from __future__ import annotations

import sqlite3
from collections.abc import Mapping
from pathlib import Path

from ai_metrics.models import ProductEvent

SQL_DIR = Path(__file__).parent / "sql"

SCHEMA = """
CREATE TABLE traces (
    trace_id TEXT PRIMARY KEY,
    feature TEXT NOT NULL,
    started_at TEXT NOT NULL,
    latency_ms REAL NOT NULL,
    cost_usd REAL NOT NULL,
    blocked_by_guardrail INTEGER NOT NULL DEFAULT 0
);
CREATE TABLE product_events (
    event_id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    occurred_at TEXT NOT NULL,  -- ISO 8601 UTC
    user_id TEXT NOT NULL,
    segment TEXT NOT NULL,
    feature TEXT NOT NULL,
    trace_id TEXT NOT NULL,
    prompt_version TEXT NOT NULL,
    model_version TEXT NOT NULL,
    payload TEXT NOT NULL  -- JSON with the remaining fields
);
CREATE TABLE eligible_users (
    user_id TEXT NOT NULL,
    feature TEXT NOT NULL,
    segment TEXT NOT NULL,
    PRIMARY KEY (user_id, feature)
);
CREATE TABLE complaints (
    complaint_id TEXT PRIMARY KEY,
    trace_id TEXT NOT NULL,  -- the AI answer the user complained about
    user_id TEXT NOT NULL,
    occurred_at TEXT NOT NULL  -- ISO 8601 UTC
);
"""


def connect() -> sqlite3.Connection:
    """Open an in-memory database with `SCHEMA` applied. Works as is."""
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    return conn


class SqliteEventSink:
    """`EventSink` that writes into `product_events`: the backend half of part 1, so events the
    emitter sends are the ones the SQL models and the trace-join check read."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def send(self, event: ProductEvent) -> None:
        """Insert one row: the shared fields into their columns (`occurred_at` converted to UTC,
        ISO 8601), the type-specific fields (`suggestion_id`, texts, `task_id`...) as JSON in
        `payload`. A repeated `event_id` must not create a second row (at-least-once delivery).
        """
        raise NotImplementedError


def run_sql_model(
    conn: sqlite3.Connection, name: str, params: Mapping[str, object] | None = None
) -> list[sqlite3.Row]:
    """Read `sql/<name>.sql`, run it with named parameters (`:feature`, `:as_of`...) and fetch rows.

    Raises FileNotFoundError for an unknown model name.
    """
    raise NotImplementedError


def seed_demo_data(conn: sqlite3.Connection, *, seed: int = 0) -> None:
    """Fill the tables with a deterministic demo dataset for the tests.

    Must include: 500 users in two segments (`free` and `pro`), 8 weeks of events, every event
    joined to a trace (the trace-join check must find 100%, so no orphans), some guardrail-blocked
    traces and some complaints. Two `prompt_version`s around a release date in the middle of the
    window: after the release acceptance rises, but `task_completed` durations do not improve
    (the proxy metric moves opposite to the outcome, for the release review of part 4). Export the
    release date and the two versions as module constants.
    """
    raise NotImplementedError
