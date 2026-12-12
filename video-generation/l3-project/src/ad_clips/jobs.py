"""Job persistence: what lets queued and running jobs survive a worker restart."""

from __future__ import annotations

from datetime import datetime
from typing import Protocol

from ad_clips.models import Job, JobStatus


class JobStore(Protocol):
    """Durable job storage. Implementations must be safe for several workers."""

    def create(self, job: Job) -> None:
        """Persist a new job. Raises `ValueError` if the id already exists."""
        ...

    def get(self, job_id: str) -> Job | None: ...

    def save(self, job: Job) -> None:
        """Overwrite an existing job. Raises `KeyError` if unknown."""
        ...

    def claim_next(self, now: datetime) -> Job | None:
        """Atomically move the oldest QUEUED job to RUNNING (set `started_at`, bump `attempts`)
        and return it; None when the queue is empty. Two workers never claim the same job."""
        ...

    def list_running(self) -> list[Job]:
        """Jobs in RUNNING, used on worker start to find jobs orphaned by a crash."""
        ...


class InMemoryJobStore:
    """Single-process fake (test infrastructure, already working). It keeps jobs in a dict, so
    it does NOT model durability: `simulate_restart()` returns a new store over the same dict
    to mimic a worker restart against a durable database."""

    def __init__(self, jobs: dict[str, Job] | None = None) -> None:
        self._jobs: dict[str, Job] = jobs if jobs is not None else {}

    def simulate_restart(self) -> InMemoryJobStore:
        return InMemoryJobStore(self._jobs)

    def create(self, job: Job) -> None:
        if job.id in self._jobs:
            raise ValueError(f"duplicate job id {job.id}")
        self._jobs[job.id] = job.model_copy(deep=True)

    def get(self, job_id: str) -> Job | None:
        job = self._jobs.get(job_id)
        return job.model_copy(deep=True) if job else None

    def save(self, job: Job) -> None:
        if job.id not in self._jobs:
            raise KeyError(job.id)
        self._jobs[job.id] = job.model_copy(deep=True)

    def claim_next(self, now: datetime) -> Job | None:
        queued = [j for j in self._jobs.values() if j.status == JobStatus.QUEUED]
        if not queued:
            return None
        job = min(queued, key=lambda j: j.created_at)
        job.status = JobStatus.RUNNING
        job.started_at = now
        job.attempts += 1
        return job.model_copy(deep=True)

    def list_running(self) -> list[Job]:
        return [
            j.model_copy(deep=True) for j in self._jobs.values() if j.status == JobStatus.RUNNING
        ]


class SqliteJobStore:
    """A durable `JobStore` on SQLite (or PostgreSQL if you prefer). Your work: the schema, the
    atomic `claim_next` and persistence across process restarts."""

    def __init__(self, path: str) -> None:
        raise NotImplementedError

    def create(self, job: Job) -> None:
        raise NotImplementedError

    def get(self, job_id: str) -> Job | None:
        raise NotImplementedError

    def save(self, job: Job) -> None:
        raise NotImplementedError

    def claim_next(self, now: datetime) -> Job | None:
        """One transaction (for SQLite `BEGIN IMMEDIATE`) so two worker processes never claim
        the same job."""
        raise NotImplementedError

    def list_running(self) -> list[Job]:
        raise NotImplementedError
