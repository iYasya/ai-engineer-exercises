"""Criterion 1: reversible pseudonymisation before the provider call."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_spans_become_typed_numbered_placeholders() -> None:
    pytest.skip(TODO)


def test_same_value_gets_same_placeholder() -> None:
    pytest.skip(TODO)


def test_overlapping_spans_raise_value_error() -> None:
    pytest.skip(TODO)


def test_restore_puts_original_values_back() -> None:
    pytest.skip(TODO)


def test_restore_leaves_unknown_placeholders_untouched() -> None:
    pytest.skip(TODO)


def test_restore_does_not_rescan_restored_values() -> None:
    pytest.skip(TODO)


def test_placeholder_map_repr_hides_values() -> None:
    pytest.skip(TODO)


def test_provider_request_body_contains_no_original_value() -> None:
    pytest.skip(TODO)


def test_gateway_restores_values_in_the_answer() -> None:
    pytest.skip(TODO)


def test_gateway_does_not_call_provider_when_detection_fails() -> None:
    pytest.skip(TODO)
