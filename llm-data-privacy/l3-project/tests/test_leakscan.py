"""Criterion 2: logs and traces contain no original PII value."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_scan_finds_value_in_log_record() -> None:
    pytest.skip(TODO)


def test_scan_is_case_insensitive() -> None:
    pytest.skip(TODO)


def test_leak_report_contains_hash_not_value() -> None:
    pytest.skip(TODO)


def test_gateway_run_logs_contain_no_original_pii() -> None:
    pytest.skip(TODO)


def test_gateway_run_traces_contain_no_original_pii() -> None:
    pytest.skip(TODO)


def test_scan_catches_a_deliberately_leaky_logger() -> None:
    pytest.skip(TODO)
