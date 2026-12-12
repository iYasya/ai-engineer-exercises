"""Test plan: report, recommendation with a quality threshold, one-command reproducibility."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_report_has_one_row_per_variant_in_plan_order() -> None:
    pytest.skip(TODO)


def test_report_includes_segment_breakdown() -> None:
    pytest.skip(TODO)


def test_recommend_picks_fastest_variant_within_threshold() -> None:
    pytest.skip(TODO)


def test_recommend_rejects_variant_that_fails_in_one_segment() -> None:
    pytest.skip(TODO)


def test_recommend_falls_back_to_baseline_when_nothing_qualifies() -> None:
    pytest.skip(TODO)


def test_run_study_writes_report_and_is_reproducible() -> None:
    """Two runs with the FakeBackend produce byte-identical report.md."""
    pytest.skip(TODO)


@pytest.mark.gpu
def test_real_vllm_smoke_run() -> None:
    """Needs the `gpu` extra, a CUDA GPU and weights; deselected by default."""
    pytest.skip(TODO)
