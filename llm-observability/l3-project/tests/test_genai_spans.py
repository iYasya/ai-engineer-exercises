"""Task 2: manual GenAI-convention instrumentation of one LLM call."""

import pytest

TODO = "write this test"


def test_span_is_named_chat_model_with_client_kind() -> None:
    pytest.skip(TODO)


def test_span_has_operation_provider_and_request_model_attributes() -> None:
    pytest.skip(TODO)


def test_span_has_response_model_and_token_usage_from_the_response() -> None:
    """The response model differs from the requested alias in `FakeLlm`."""
    pytest.skip(TODO)


def test_llm_span_is_a_child_of_the_current_span() -> None:
    pytest.skip(TODO)


def test_error_sets_error_type_status_error_and_reraises() -> None:
    pytest.skip(TODO)


def test_user_id_is_a_span_attribute() -> None:
    pytest.skip(TODO)


def test_stream_span_ends_after_the_last_chunk_not_before() -> None:
    pytest.skip(TODO)


def test_stream_records_time_to_first_chunk_and_final_usage() -> None:
    pytest.skip(TODO)


def test_stream_abandoned_by_the_consumer_still_ends_the_span() -> None:
    pytest.skip(TODO)


def test_content_is_captured_in_staging_only_when_enabled() -> None:
    pytest.skip(TODO)


def test_content_is_never_captured_in_production() -> None:
    pytest.skip(TODO)
