"""The worker: claims jobs, runs the safety check and the generator, enforces the time limit."""

from __future__ import annotations

from collections.abc import Callable
from datetime import datetime, timedelta
from pathlib import Path

from ad_clips.encoding import VideoEncoder
from ad_clips.generator import VideoGenerator
from ad_clips.jobs import JobStore
from ad_clips.models import GenerationParams, Job
from ad_clips.notify import WebhookNotifier
from ad_clips.safety import SafetyChecker


class Worker:
    def __init__(
        self,
        store: JobStore,
        generator: VideoGenerator,
        safety: SafetyChecker,
        params: GenerationParams,
        output_dir: Path,
        time_limit: timedelta,
        *,
        encoder: VideoEncoder,
        notifier: WebhookNotifier,
        clock: Callable[[], datetime],
        max_attempts: int = 3,
    ) -> None:
        """`clock` returns an aware UTC datetime (`finished_at`, duration of a run); tests pass a
        fake one. `encoder` writes the marked video; `notifier` calls the job's webhook."""
        raise NotImplementedError

    def recover(self, now: datetime) -> list[str]:
        """On start: put jobs left RUNNING by a crashed worker back to QUEUED (or FAILED once
        `attempts` reaches `max_attempts`). Returns the ids of the touched jobs."""
        raise NotImplementedError

    def run_once(self, now: datetime) -> Job | None:
        """Claim one job and process it; None if the queue is empty.

        Order: safety check first (blocked -> BLOCKED, the generator is never called); then
        generate (pick and record a random seed if the request has none); `encoder.encode`
        (provenance included); write the file under `output_dir`; store the `ClipMetadata`;
        SUCCEEDED with `finished_at = clock()`. A `GenerationError` or a run longer than
        `time_limit` (measured with `clock`; enforcing it on a hung generator needs a thread or
        process timeout, your choice) moves the job to FAILED with an `error`; the worker keeps
        running. On SUCCEEDED, FAILED and BLOCKED it calls `notifier.notify` when the request
        has a `webhook_url`; a notifier exception is logged and never changes the status.
        """
        raise NotImplementedError
