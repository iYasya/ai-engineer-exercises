"""Test plan: a real provider (marker `live`, deselected by default)."""

from __future__ import annotations

import pytest

TODO = "not written yet"


@pytest.mark.live
def test_http_upstream_completes_against_a_real_openai_compatible_provider() -> None:
    pytest.skip(TODO)


@pytest.mark.live
def test_measured_p95_overhead_is_recorded_in_the_docs() -> None:
    pytest.skip(TODO)
