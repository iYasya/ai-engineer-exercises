"""Reading the schema from the demo database."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_load_schema_reads_comments_foreign_keys_and_samples() -> None:
    pytest.skip(TODO)


def test_pii_columns_have_no_samples() -> None:
    pytest.skip(TODO)
