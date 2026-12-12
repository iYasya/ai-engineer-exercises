"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_report_has_section_per_model_version() -> None:
    pytest.skip(TODO)


def test_report_never_mixes_versions_in_one_series() -> None:
    pytest.skip(TODO)


def test_report_version_without_data_says_no_data() -> None:
    pytest.skip(TODO)


def test_report_table_columns_are_week_psi_per_top_feature_precision_recall() -> None:
    pytest.skip(TODO)
