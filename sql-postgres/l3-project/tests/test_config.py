"""Test plan for the parts that need no database (this file keeps the default run non-empty)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_settings_read_database_url_from_environment() -> None:
    pytest.skip(TODO)


def test_make_engine_is_lazy_and_enables_pool_pre_ping() -> None:
    pytest.skip(TODO)


def test_statement_builders_compile_for_postgresql_dialect() -> None:
    """Compile each `queries.py` statement with the PostgreSQL dialect; check `@>`, `OUTER JOIN`."""
    pytest.skip(TODO)
