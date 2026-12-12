"""Test plan: end-to-end checks on a kind cluster you created yourself. Marker `cluster`,
deselected by default; run with `uv run pytest -m cluster`."""

from __future__ import annotations

import pytest

TODO = "not written yet"
pytestmark = pytest.mark.cluster


def test_two_replicas_ready_and_port_forward_answers() -> None:
    pytest.skip(TODO)


def test_provider_outage_does_not_restart_pods() -> None:
    """Hint: point the pods at an unreachable provider, compare restartCount before/after."""
    pytest.skip(TODO)


def test_rollout_restart_under_load_breaks_zero_streams() -> None:
    """Uses rollout_probe against a port-forward; assert `RolloutReport.broken == 0`."""
    pytest.skip(TODO)


def test_hpa_scales_up_under_load_and_back_down_without_errors() -> None:
    """Run `load/k6.js` (50 VUs, 5 min) against the fake provider and sample replicas, in-flight
    requests, p95 and errors every minute (the scale table). Assert at least 4 replicas at the
    peak, 2 replicas at the end and 0 errors."""
    pytest.skip(TODO)


def test_gpu_pod_pending_with_insufficient_gpu_event_in_kind() -> None:
    pytest.skip(TODO)


def test_cpu_pods_do_not_land_on_tainted_gpu_node() -> None:
    pytest.skip(TODO)
