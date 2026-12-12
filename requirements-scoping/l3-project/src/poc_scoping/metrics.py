"""Acceptance metrics over a test set."""

from __future__ import annotations

from poc_scoping.models import (
    AcceptanceCriterion,
    AcceptanceReport,
    CriterionResult,
    Order,
)

METRIC_NAMES = ("po_number_accuracy", "delivery_date_accuracy", "line_f1", "order_exact_match")


def compute_metrics(expected: list[Order], actual: list[Order]) -> dict[str, float]:
    """Compute every metric in `METRIC_NAMES`, each in [0, 1].

    - `po_number_accuracy`, `delivery_date_accuracy`: share of emails where the field equals
      the expected value (`None == None` counts as correct).
    - `line_f1`: micro F1 over (sku, quantity) pairs across all emails.
    - `order_exact_match`: share of emails where the whole `Order` is equal (line order ignored).

    Raises `ValueError` if the lists differ in length or are empty.
    """
    raise NotImplementedError


def check_criteria(
    metrics: dict[str, float], criteria: list[AcceptanceCriterion]
) -> list[CriterionResult]:
    """Evaluate each criterion against `metrics`. Raises `KeyError` for an unknown metric."""
    raise NotImplementedError


def build_report(
    expected: list[Order], actual: list[Order], criteria: list[AcceptanceCriterion]
) -> AcceptanceReport:
    """Combine `compute_metrics` and `check_criteria` into an `AcceptanceReport`."""
    raise NotImplementedError
