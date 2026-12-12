"""Execution accuracy of the real pipeline against the demo database. Run on demand."""

from __future__ import annotations

import pytest

TODO = "not written yet"

pytestmark = pytest.mark.integration


def test_full_eval_set_has_at_least_50_cases_in_all_four_categories() -> None:
    """`eval/` on Pagila: 50+ cases (the 20 from L2 Task 3 included), every difficulty category
    present, and at least 5 ambiguous cases."""
    pytest.skip(TODO)


def test_execution_accuracy_report_per_category() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_live_model_asks_clarifying_question_for_vague_request() -> None:
    pytest.skip(TODO)
