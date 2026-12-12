"""Test plan: real model, `pytest -m live`. Each test is skipped until written."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_anthropic_classifier_returns_json_label_for_a_clear_payment_ticket() -> None:
    pytest.skip(TODO)
