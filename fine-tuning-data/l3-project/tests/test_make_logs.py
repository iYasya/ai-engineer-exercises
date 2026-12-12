"""Synthetic logs built from Bitext rows (project input)."""

from __future__ import annotations

from pathlib import Path

import pytest

TODO = "write this test"


def test_logs_are_reproducible_for_a_seed() -> None:
    """Same rows and seed -> identical logs; a different seed -> different customers or PII."""
    pytest.skip(TODO)


def test_every_customer_has_several_logs() -> None:
    """About `n_customers` distinct ids, each with more than one log."""
    pytest.skip(TODO)


def test_planted_pii_and_duplicates_have_the_requested_share() -> None:
    """Count Faker emails/phones and exact/near copies against `pii_share` and `dup_share`."""
    pytest.skip(TODO)


def test_invalid_arguments_raise_value_error() -> None:
    """No rows, `n_customers < 1`, a share outside 0..1."""
    pytest.skip(TODO)


def test_main_writes_raw_logs_jsonl(tmp_path: Path) -> None:
    """`main([bitext.jsonl, out.jsonl, ...])` returns 0 and writes one valid `RawLog` per line."""
    pytest.skip(TODO)
