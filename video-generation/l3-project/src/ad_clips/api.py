"""HTTP API: submit a job, poll its status, optional webhook on completion."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime

from fastapi import FastAPI

from ad_clips.jobs import JobStore


def create_app(store: JobStore, *, clock: Callable[[], datetime]) -> FastAPI:
    """Build the app. `clock` returns an aware UTC datetime and sets `Job.created_at` (the queue
    order); tests pass a fixed one.

    - `POST /clips` (image upload + `motion_prompt`, optional `webhook_url`, `consent_confirmed`,
      `seed`): validate, create a QUEUED job, return 202 with `{"job_id": ...}`. It never
      generates anything itself. Empty prompt or an empty/non-image upload -> 422 (decode the
      upload with Pillow, a core dependency).
    - `GET /clips/{job_id}`: status, `error`, `metadata` and a video URL once SUCCEEDED;
      404 for an unknown id.
    - On SUCCEEDED, FAILED and BLOCKED the worker (or a notifier you add) POSTs the status to
      `webhook_url` if one was given; webhook failures must not change the job status.
    """
    raise NotImplementedError
