"""Test plan: latency / cost / CLIPScore report for two configurations (criterion 4)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_percentile_of_known_values() -> None:
    pytest.skip(TODO)


def test_percentile_interpolates_between_ranks() -> None:
    pytest.skip(TODO)


def test_percentile_rejects_empty_input_and_out_of_range_q() -> None:
    pytest.skip(TODO)


def test_cost_per_image_from_gpu_price_and_seconds() -> None:
    pytest.skip(TODO)


def test_build_report_computes_p50_p95_and_mean_clip() -> None:
    pytest.skip(TODO)


def test_build_report_rejects_length_mismatch() -> None:
    pytest.skip(TODO)


def test_render_markdown_has_one_row_per_config() -> None:
    pytest.skip(TODO)


def test_render_markdown_columns_are_config_p50_p95_cost_clip() -> None:
    pytest.skip(TODO)


def test_measure_config_runs_warmup_extra_and_times_each_call_with_the_timer() -> None:
    """The warm-up runs are extra (not timed, not counted); every case is timed once.

    Use the `service` fixture, `FakeClipScorer` and a scripted timer."""
    pytest.skip(TODO)


def test_measure_config_counts_ten_photos_times_two_scenes() -> None:
    """20 cases give `n_images == 20` whatever `warmup` is (the warm-up runs are extra)."""
    pytest.skip(TODO)


def test_measure_config_rejects_empty_cases_and_negative_warmup() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_full_steps_vs_distilled_few_step_on_real_pipeline() -> None:
    """Runs 10 photos x 2 scenes through 30-step SDXL inpainting and through a distilled few-step
    setup (SDXL-Lightning or LCM-LoRA, 4-8 steps) on the same GPU; produces the README table."""
    pytest.skip(TODO)
