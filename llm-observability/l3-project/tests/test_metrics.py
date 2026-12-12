"""Task 4 / project criterion 3: latency, token and cost metrics with low cardinality."""

import pytest

TODO = "write this test"


def test_duration_histogram_has_model_feature_status_provider_attributes() -> None:
    pytest.skip(TODO)


def test_token_histogram_splits_input_and_output_by_token_type() -> None:
    pytest.skip(TODO)


def test_cost_counter_uses_the_price_config() -> None:
    pytest.skip(TODO)


def test_user_id_is_never_a_metric_attribute() -> None:
    """Many different user ids must not create more than one series."""
    pytest.skip(TODO)


def test_error_call_records_duration_with_error_status_and_no_tokens_or_cost() -> None:
    pytest.skip(TODO)


def test_ttft_recorded_only_for_streaming_calls() -> None:
    pytest.skip(TODO)


def test_unknown_model_price_raises_instead_of_guessing() -> None:
    pytest.skip(TODO)


def test_price_config_loads_infra_prices_yaml(infra_dir: object) -> None:
    pytest.skip(TODO)
