"""Criterion 4: load by alias only; switching alias switches the model without deploy."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_model_uri_uses_alias_and_no_version() -> None:
    """"""
    pytest.skip(TODO)


def test_predict_loads_model_behind_alias() -> None:
    """"""
    pytest.skip(TODO)


def test_switching_alias_changes_served_version_without_restart() -> None:
    """"""
    pytest.skip(TODO)


def test_server_reloads_only_when_alias_target_changes() -> None:
    """"""
    pytest.skip(TODO)


def test_missing_alias_raises_lookup_error() -> None:
    """"""
    pytest.skip(TODO)


def test_registry_outage_keeps_serving_loaded_version() -> None:
    """"""
    pytest.skip(TODO)


def test_serving_code_contains_no_hardcoded_version_number() -> None:
    """Grep the serving module source."""
    pytest.skip(TODO)
