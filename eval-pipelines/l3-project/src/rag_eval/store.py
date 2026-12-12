"""Persistence of runs as JSON files (a PostgreSQL store would implement the same functions)."""

from __future__ import annotations

from pathlib import Path

from rag_eval.models import EvalCase, RagAnswer, RunRecord


def save_run(record: RunRecord, directory: Path) -> Path:
    """Write `<run_id>.json` (stable key order, indented) and return its path. Refuses to
    overwrite an existing run: raises `FileExistsError`."""
    raise NotImplementedError


def load_run(path: Path) -> RunRecord:
    """Read a stored run; raises `ValueError` for a file that is not a valid `RunRecord`."""
    raise NotImplementedError


def git_sha() -> str:
    """Current commit from `git rev-parse HEAD`; `GITHUB_SHA` wins when set; `"unknown"` outside
    a repository."""
    raise NotImplementedError


class FileTraceSink:
    """`TraceSink` on disk: one JSON file per trace under `directory/<run_id>/<case_id>.json`
    holding the case and the full `RagAnswer`. Swap it for Langfuse or similar in production;
    the runner only sees the protocol."""

    def __init__(self, directory: Path) -> None:
        self.directory = directory

    def record(self, run_id: str, case: EvalCase, answer: RagAnswer) -> str:
        """Write the trace and return its id (`"<run_id>/<case_id>"`). Raises `FileExistsError`
        when that trace already exists (runs are immutable)."""
        raise NotImplementedError

    def get(self, trace_id: str) -> RagAnswer:
        """Read a trace back. Raises `KeyError` for an unknown id, `ValueError` for a corrupt
        file."""
        raise NotImplementedError
