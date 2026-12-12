"""Test plan: replace each `pytest.skip` with a real test."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_compose_pins_a_non_latest_vllm_version() -> None:
    """Compare against a copy of the file with the tag changed to `latest`."""
    pytest.skip(TODO)


def test_compose_mounts_named_volume_at_hf_cache() -> None:
    pytest.skip(TODO)


def test_compose_reserves_gpus() -> None:
    pytest.skip(TODO)


def test_compose_healthcheck_probes_health_with_start_period() -> None:
    pytest.skip(TODO)


def test_compose_api_key_comes_from_environment_not_literal() -> None:
    pytest.skip(TODO)


def test_compose_missing_file_raises() -> None:
    pytest.skip(TODO)


def test_proxy_rejects_missing_or_wrong_bearer_key_with_401() -> None:
    pytest.skip(TODO)


def test_proxy_key_is_a_template_variable_not_a_literal() -> None:
    pytest.skip(TODO)


def test_proxy_sets_read_and_send_timeouts() -> None:
    pytest.skip(TODO)


def test_proxy_disables_buffering_for_streaming() -> None:
    pytest.skip(TODO)


def test_dashboard_has_running_waiting_and_kv_cache_panels() -> None:
    pytest.skip(TODO)


def test_dashboard_has_ttft_histogram_quantile_panel() -> None:
    pytest.skip(TODO)


def test_dashboard_invalid_json_raises() -> None:
    pytest.skip(TODO)


def test_prometheus_config_scrapes_vllm_metrics() -> None:
    pytest.skip(TODO)


def test_real_deploy_files_have_no_findings() -> None:
    """Run every check against `deploy_dir`; the project passes when this does."""
    pytest.skip(TODO)
