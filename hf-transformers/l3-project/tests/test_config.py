"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_load_config_reads_valid_yaml() -> None:
    pytest.skip(TODO)


def test_load_config_rejects_unknown_keys() -> None:
    pytest.skip(TODO)


def test_load_config_missing_file_raises() -> None:
    pytest.skip(TODO)


def test_config_requires_pinned_revisions() -> None:
    pytest.skip(TODO)
