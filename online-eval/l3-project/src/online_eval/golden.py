"""Step 4: reviewed production failures flow back into the offline golden set."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from pydantic import BaseModel

from online_eval.models import TraceRecord


class ReviewedFailure(BaseModel):
    """A trace a human reviewed and judged wrong, with the corrected reference answer."""

    trace: TraceRecord
    reference_output: str
    reviewer: str
    note: str = ""


def next_version(dataset_dir: Path) -> str:
    """Given `golden_v1.jsonl ... golden_vN.jsonl` in `dataset_dir`, return `"vN+1"`
    (`"v1"` for an empty directory)."""
    raise NotImplementedError


def export_failures(failures: Sequence[ReviewedFailure], dataset_dir: Path) -> Path:
    """Write `golden_v<N+1>.jsonl` = all cases of the latest version + the new failures, tagged
    `source: "production-failure"`. Never edit an existing version file. A failure whose trace id
    is already in the set is skipped (re-exporting is idempotent in content). Returns the path
    of the new file. Raises `ValueError` for an empty `failures`."""
    raise NotImplementedError
