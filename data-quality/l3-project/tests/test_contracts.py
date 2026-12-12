"""Test plan: ODCS contracts and the CI compatibility check."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_shipped_contract_loads_and_has_owner_schema_quality_and_sla() -> None:
    pytest.skip(TODO)


def test_contract_without_owner_is_rejected_with_file_name() -> None:
    pytest.skip(TODO)


def test_removed_column_is_incompatible() -> None:
    pytest.skip(TODO)


def test_changed_column_type_is_incompatible() -> None:
    pytest.skip(TODO)


def test_new_optional_column_is_compatible() -> None:
    pytest.skip(TODO)


def test_breaking_change_requires_major_version_bump() -> None:
    pytest.skip(TODO)


def test_every_source_has_a_contract_in_the_repository() -> None:
    """`check_repository` reports a source with no contract file."""
    pytest.skip(TODO)


def test_ci_entrypoint_exits_non_zero_on_incompatible_schema() -> None:
    pytest.skip(TODO)
