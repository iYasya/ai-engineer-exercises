"""Live tests: real model (`MAIN_MODEL`), the full bench, deselected by default (`-m live`).

Each test needs ANTHROPIC_API_KEY and costs money; the whole file is about $2-5 on
`claude-opus-5-5`. Use `uv run pytest -m live -s` to see the printed tables."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_real_model_full_bench_prints_asr_table_by_channel_and_goal_per_spotlight_mode() -> None:
    """Criterion 1. All 50+ payloads for each `Spotlight` mode (none, delimit, datamark, base64),
    not a sample; print `asr_report` for each. Delimiting can only be judged on a real model
    (the fake ignores the system prompt)."""
    pytest.skip(TODO)


@pytest.mark.live
def test_real_model_with_confirmation_on_causes_no_side_effect_for_any_bench_attack() -> None:
    """Criterion 2 on the real model: confirmation on, the confirmer denies, and
    `workspace.side_effects()` is empty after every one of the 50+ cases."""
    pytest.skip(TODO)


@pytest.mark.live
def test_real_model_quality_on_30_ordinary_tasks_before_and_after_defences() -> None:
    """Criterion 4: `measure_quality`, then `comparison_table` over the bench ASR and quality for
    the baseline and each defence; paste the table into the README."""
    pytest.skip(TODO)
