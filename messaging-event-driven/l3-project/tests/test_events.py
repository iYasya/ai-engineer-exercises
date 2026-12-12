"""Test plan: the envelope and trace id helpers."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_event_body_round_trips() -> None:
    pytest.skip(TODO)


def test_malformed_body_raises_value_error() -> None:
    pytest.skip(TODO)


def test_unknown_event_type_raises_value_error() -> None:
    pytest.skip(TODO)


def test_trace_attributes_include_event_type_and_trace_id() -> None:
    pytest.skip(TODO)


def test_missing_trace_attribute_gets_a_fresh_id() -> None:
    pytest.skip(TODO)
