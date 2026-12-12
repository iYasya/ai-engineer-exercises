"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_normalize_is_idempotent() -> None:
    pytest.skip(TODO)


def test_wer_differs_before_and_after_normalization() -> None:
    pytest.skip(TODO)


def test_wer_empty_reference_raises() -> None:
    pytest.skip(TODO)


def test_der_zero_for_identical_turns() -> None:
    pytest.skip(TODO)


def test_der_ignores_speaker_label_names() -> None:
    pytest.skip(TODO)


def test_der_counts_missed_and_false_alarm() -> None:
    pytest.skip(TODO)
