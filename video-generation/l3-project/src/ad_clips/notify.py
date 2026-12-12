"""Webhook notifications on terminal job states."""

from __future__ import annotations

from typing import Protocol

from ad_clips.models import Job


class WebhookNotifier(Protocol):
    def notify(self, url: str, job: Job) -> None:
        """POST `{"job_id", "status", "error"}` to `url`. Raises on failure; the caller decides
        that a failed webhook never changes the job status."""
        ...


class RecordingNotifier:
    """Test infrastructure (already working): records calls; `fail=True` raises
    `ConnectionError` on every call (to test that webhook failures are swallowed)."""

    def __init__(self, fail: bool = False) -> None:
        self.fail = fail
        self.sent: list[tuple[str, str, str]] = []  # (url, job_id, status)

    def notify(self, url: str, job: Job) -> None:
        if self.fail:
            raise ConnectionError(f"webhook {url} unreachable")
        self.sent.append((url, job.id, job.status.value))


class HttpWebhookNotifier:
    """The real notifier over `httpx2.Client` (pydantic's fork of httpx; `import httpx2`) with a
    short timeout. Raises `httpx2.HTTPError` on network errors and non-2xx responses."""

    def __init__(self, timeout_s: float = 5.0) -> None:
        raise NotImplementedError

    def notify(self, url: str, job: Job) -> None:
        raise NotImplementedError
