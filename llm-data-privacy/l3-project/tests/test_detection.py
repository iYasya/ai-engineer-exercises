"""Criterion 1: detection and recall."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.presidio
def test_presidio_detector_finds_names_emails_phones_ibans() -> None:
    pytest.skip(TODO)


@pytest.mark.presidio
def test_custom_recognizer_finds_internal_customer_id() -> None:
    pytest.skip(TODO)


@pytest.mark.presidio
def test_overlapping_results_are_resolved_to_one_span() -> None:
    pytest.skip(TODO)


def test_load_labelled_tickets_rejects_span_outside_text() -> None:
    pytest.skip(TODO)


def test_labelled_set_has_200_tickets_including_internal_ids() -> None:
    pytest.skip(TODO)


def test_recall_is_computed_per_type_not_averaged() -> None:
    pytest.skip(TODO)


def test_recall_for_unlabelled_type_has_zero_expected() -> None:
    pytest.skip(TODO)


@pytest.mark.presidio
def test_recall_on_labelled_set_is_at_least_95_percent_for_every_type() -> None:
    pytest.skip(TODO)
