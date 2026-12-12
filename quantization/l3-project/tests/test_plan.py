"""Test plan: plan loading and validation."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_valid_plan_passes() -> None:
    pytest.skip(TODO)


def test_fewer_than_three_variants_rejected() -> None:
    pytest.skip(TODO)


def test_first_variant_must_be_bf16_baseline() -> None:
    pytest.skip(TODO)


def test_requires_int8_or_fp8_and_int4_variant() -> None:
    pytest.skip(TODO)


def test_gptq_awq_need_256_to_512_calibration_samples() -> None:
    pytest.skip(TODO)


def test_duplicate_variant_names_rejected() -> None:
    pytest.skip(TODO)


def test_load_concurrency_and_perplexity_window_are_validated() -> None:
    pytest.skip(TODO)


def test_load_plan_reports_bad_json_as_value_error() -> None:
    pytest.skip(TODO)
