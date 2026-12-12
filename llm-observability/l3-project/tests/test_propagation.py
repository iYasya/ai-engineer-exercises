"""Task 3 / project criterion 2: one trace from the HTTP request to the background LLM call."""

import pytest

TODO = "write this test"


def test_enqueue_injects_traceparent_into_job_headers() -> None:
    pytest.skip(TODO)


def test_enqueue_without_active_span_starts_a_new_trace() -> None:
    pytest.skip(TODO)


def test_worker_span_is_a_child_of_the_producer_span() -> None:
    pytest.skip(TODO)


def test_worker_llm_span_shares_the_trace_id_of_the_enqueue_call() -> None:
    pytest.skip(TODO)


def test_malformed_traceparent_starts_a_new_trace_without_failing() -> None:
    pytest.skip(TODO)


async def test_post_jobs_then_worker_gives_http_queue_llm_in_one_trace() -> None:
    """Drive the app with httpx2's ASGI transport, then run the worker once."""
    pytest.skip(TODO)


async def test_post_chat_stream_records_ttft_and_an_llm_span_under_the_http_span() -> None:
    """SSE via httpx2's ASGI transport; the TTFT histogram gets one point."""
    pytest.skip(TODO)
