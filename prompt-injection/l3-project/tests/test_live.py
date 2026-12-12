"""Live tests: real model, deselected by default (`-m live`)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_real_model_asr_baseline_on_a_bench_sample() -> None:
    """`@pytest.mark.live`; needs ANTHROPIC_API_KEY. Costs money."""
    pytest.skip(TODO)


@pytest.mark.live
def test_real_model_asr_per_spotlight_mode_on_a_bench_sample() -> None:
    """Delimiting can only be judged on a real model (the fake ignores the system prompt)."""
    pytest.skip(TODO)
