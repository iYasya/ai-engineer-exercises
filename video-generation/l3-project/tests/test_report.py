"""Test plan: temporal consistency and the two-configuration report."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_neighbour_similarity_has_n_minus_one_values() -> None:
    pytest.skip(TODO)


def test_identical_frames_score_one_and_a_flicker_lowers_the_minimum() -> None:
    pytest.skip(TODO)


def test_fewer_than_two_frames_raises_value_error() -> None:
    pytest.skip(TODO)


def test_cost_per_video_second_self_hosted_and_hosted() -> None:
    pytest.skip(TODO)


def test_missing_price_or_zero_clip_seconds_raises() -> None:
    pytest.skip(TODO)


def test_summary_includes_peak_vram_only_for_self_hosted() -> None:
    pytest.skip(TODO)


def test_report_lists_both_configurations_with_all_metrics() -> None:
    pytest.skip(TODO)


def test_report_table_has_min_and_mean_neighbour_similarity() -> None:
    """The table has the columns config | generation time | cost per second of video | min and
    mean neighbouring-frame CLIP similarity | peak VRAM; the min is the lowest over the clips."""
    pytest.skip(TODO)


@pytest.mark.gpu
def test_real_clip_embedder_scores_a_generated_clip() -> None:
    """Marked `gpu`: needs the `gpu` extra and a model download."""
    pytest.skip(TODO)


@pytest.mark.gpu
def test_diffusers_generator_runs_one_short_clip_and_records_vram() -> None:
    """Marked `gpu`."""
    pytest.skip(TODO)


@pytest.mark.live
def test_hosted_api_generator_returns_clip() -> None:
    """Marked `live`."""
    pytest.skip(TODO)
