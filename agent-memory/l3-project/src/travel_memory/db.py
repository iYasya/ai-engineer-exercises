"""PostgreSQL connection helpers."""

from __future__ import annotations

from pathlib import Path

import psycopg

SCHEMA_PATH = Path(__file__).with_name("schema.sql")


def connect(url: str) -> psycopg.Connection[tuple[object, ...]]:
    """Open a connection with the pgvector types registered (`pgvector.psycopg.register_vector`)."""
    raise NotImplementedError


def apply_schema(conn: psycopg.Connection[tuple[object, ...]]) -> None:
    """Run `schema.sql`. Idempotent: calling it twice must not fail."""
    raise NotImplementedError
