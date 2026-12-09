"""Test plan: replace each `pytest.skip` with a real test. ≥ 25 tests in the whole suite."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_hash_and_verify_password_round_trip() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize(
    "case", ["wrong_signature", "expired", "missing_sub", "sub_not_uuid", "garbage", "empty"]
)
def test_decode_rejects_bad_tokens(case: str) -> None:
    pytest.skip(TODO)
