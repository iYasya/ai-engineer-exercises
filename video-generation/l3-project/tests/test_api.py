"""Test plan: the HTTP API with `InMemoryJobStore`.

Drive the app with `httpx2.AsyncClient(transport=httpx2.ASGITransport(app=app),
base_url="http://test")` in `@pytest.mark.anyio` tests (anyio ships with Starlette). FastAPI's
`TestClient` needs `httpx`, which is not installed.
"""

from __future__ import annotations

import pytest

TODO = "not written yet"


def test_post_returns_202_with_job_id_and_queues_without_generating() -> None:
    pytest.skip(TODO)


def test_get_returns_status_for_queued_running_succeeded() -> None:
    pytest.skip(TODO)


def test_get_unknown_job_is_404() -> None:
    pytest.skip(TODO)


def test_empty_prompt_or_non_image_upload_is_422() -> None:
    pytest.skip(TODO)


def test_succeeded_status_includes_metadata_and_video_url() -> None:
    pytest.skip(TODO)


def test_webhook_is_called_on_succeeded_failed_and_blocked() -> None:
    """Run the `Worker` with a `RecordingNotifier`."""
    pytest.skip(TODO)


def test_webhook_failure_does_not_change_job_status() -> None:
    """`RecordingNotifier(fail=True)`."""
    pytest.skip(TODO)
