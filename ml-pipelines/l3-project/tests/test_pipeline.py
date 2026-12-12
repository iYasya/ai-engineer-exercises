"""Test plan: pipeline steps, idempotency, single-step reruns. Replace each `pytest.skip`."""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_one_call_runs_all_five_steps_in_order() -> None:
    pytest.skip(TODO)


def test_second_run_with_same_data_skips_every_step_and_registers_nothing() -> None:
    pytest.skip(TODO)


def test_changing_params_reruns_only_the_affected_steps() -> None:
    pytest.skip(TODO)


def test_only_runs_a_single_step_from_stored_inputs() -> None:
    pytest.skip(TODO)


def test_unknown_step_name_raises_value_error() -> None:
    pytest.skip(TODO)


def test_ingest_retries_transient_errors_then_succeeds() -> None:
    pytest.skip(TODO)


def test_ingest_gives_up_after_configured_attempts() -> None:
    pytest.skip(TODO)


def test_ingest_does_not_retry_non_transient_errors() -> None:
    pytest.skip(TODO)


def test_ingest_takes_date_range_parameter() -> None:
    """The range filters on `ingested_at` (half-open: start <= date < end)."""
    pytest.skip(TODO)


@pytest.mark.integration
def test_postgres_data_source_fetches_rows_by_ingested_at_range() -> None:
    pytest.skip(TODO)


def test_validate_reports_all_violations_at_once() -> None:
    pytest.skip(TODO)


def test_validation_failure_stops_pipeline_before_training() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_train_is_deterministic_for_fixed_seed() -> None:
    """`steps.train` with scikit-learn: needs `uv sync --extra ml`."""
    pytest.skip(TODO)


def test_content_hash_is_stable_and_sensitive_to_inputs() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_cli_runs_every_step_with_file_adapters_and_reports_a_rejection() -> None:
    """`pipeline.main` uses `steps.train`, so this needs `uv sync --extra ml`. On a CSV in
    `tmp_path`; a second call is fully cached; exit 1 on a gate rejection with the report
    printed."""
    pytest.skip(TODO)


def test_file_registry_and_step_store_survive_a_new_instance() -> None:
    pytest.skip(TODO)


@pytest.mark.heavy
def test_scheduled_flow_runs_same_steps_as_cli() -> None:
    pytest.skip(TODO)
