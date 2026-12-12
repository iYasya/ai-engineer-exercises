"""Project criteria 3 and 4 over the shipped config files (no containers needed), plus the
compose smoke test that needs Docker (`integration`)."""

import pytest

TODO = "write this test"


def test_collector_config_has_no_problems(infra_dir: object) -> None:
    pytest.skip(TODO)


def test_check_collector_config_flags_a_missing_error_policy() -> None:
    """Feed `check_collector_config` a config without the ERROR policy (write it to `tmp_path`)."""
    pytest.skip(TODO)


def test_check_collector_config_flags_missing_masking_processor() -> None:
    pytest.skip(TODO)


def test_collector_masking_patterns_catch_what_redact_catches() -> None:
    """Run the Collector's regexes from the YAML over the samples used for `redact`."""
    pytest.skip(TODO)


def test_alert_rules_have_error_ratio_and_hourly_cost_alerts(infra_dir: object) -> None:
    """The error-ratio alert uses a `[5m]` window and the 0.05 threshold; the cost alert has a
    threshold number."""
    pytest.skip(TODO)


def test_dashboard_has_all_required_panels_and_no_user_id_grouping(infra_dir: object) -> None:
    pytest.skip(TODO)


def test_compose_services_reference_existing_files(infra_dir: object) -> None:
    """Every bind-mounted file and the Dockerfile exist."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_compose_up_shows_http_span_with_llm_child_in_the_trace_backend() -> None:
    """`docker compose up -d`, POST /chat, query Jaeger's HTTP API for the trace."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_tail_sampling_keeps_every_error_trace_under_load() -> None:
    pytest.skip(TODO)


@pytest.mark.integration
def test_prompt_content_reaches_the_backend_masked() -> None:
    pytest.skip(TODO)
