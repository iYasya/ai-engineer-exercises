"""Task 6 (masking) and task 8 (logs with trace ids)."""

import pytest

TODO = "write this test"


def test_log_line_is_one_json_object_with_trace_and_span_id_of_the_current_span() -> None:
    pytest.skip(TODO)


def test_log_outside_a_span_omits_trace_ids() -> None:
    pytest.skip(TODO)


def test_log_exception_goes_into_an_exception_key() -> None:
    pytest.skip(TODO)


@pytest.mark.parametrize(
    "text",
    ["mail me at ana@example.com", "call +1 (415) 555-0100 or 044 123 45 67"],
)
def test_redact_masks_email_and_phone(text: str) -> None:
    pytest.skip(TODO)


def test_redact_keeps_years_order_ids_and_token_counts() -> None:
    pytest.skip(TODO)


def test_redact_is_idempotent() -> None:
    pytest.skip(TODO)
