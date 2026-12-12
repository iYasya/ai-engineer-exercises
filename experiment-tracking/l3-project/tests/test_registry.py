"""Criterion 4: the promotion script moves the `champion` alias only when the candidate beats the
champion by a margin (plus registration with a signature)."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_register_run_model_returns_new_version() -> None:
    """"""
    pytest.skip(TODO)


def test_register_unsigned_model_is_rejected() -> None:
    """"""
    pytest.skip(TODO)


def test_register_run_without_model_raises_lookup_error() -> None:
    """"""
    pytest.skip(TODO)


def test_first_candidate_becomes_champion() -> None:
    """"""
    pytest.skip(TODO)


def test_candidate_within_margin_does_not_move_alias() -> None:
    """"""
    pytest.skip(TODO)


def test_candidate_beating_margin_moves_alias() -> None:
    """"""
    pytest.skip(TODO)


def test_candidate_exactly_at_margin_does_not_move_alias() -> None:
    """"""
    pytest.skip(TODO)


def test_promoting_current_champion_is_a_noop() -> None:
    """"""
    pytest.skip(TODO)


def test_decision_reason_is_human_readable() -> None:
    """"""
    pytest.skip(TODO)


def test_main_promotes_and_prints_the_reason() -> None:
    """`main([name, version, "--margin", ...])` with `MLFLOW_TRACKING_URI` set returns 0, moves the
    alias on a clear win, and prints the decision's reason either way."""
    pytest.skip(TODO)
