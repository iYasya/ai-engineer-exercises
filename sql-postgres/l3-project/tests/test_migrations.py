"""Test plan for the migrations. Use `alembic()` and `database_url` from conftest, not `engine`
(that fixture already migrates). Each test needs a database that starts empty.
"""

from __future__ import annotations

import pytest

pytestmark = pytest.mark.integration

TODO = "not written yet"


def test_upgrade_head_on_empty_database_creates_users_and_documents() -> None:
    pytest.skip(TODO)


def test_downgrade_base_removes_every_table_and_index() -> None:
    pytest.skip(TODO)


def test_upgrade_downgrade_upgrade_round_trip_is_clean() -> None:
    pytest.skip(TODO)


def test_autogenerate_finds_no_drift_after_upgrade() -> None:
    """`alembic check` exits 0: models and migrations agree."""
    pytest.skip(TODO)


def test_not_null_column_added_in_three_steps_on_populated_table() -> None:
    """Nullable column, backfill, then the NOT NULL constraint, with rows already present."""
    pytest.skip(TODO)


def test_versions_directory_has_a_single_head() -> None:
    pytest.skip(TODO)
