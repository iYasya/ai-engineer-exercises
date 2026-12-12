"""Orchestrated version of the pipeline (Prefect). Needs the `orchestration` extra."""

from __future__ import annotations

from pathlib import Path

from retrain_pipeline.models import DateRange, PipelineRun


def retrain_flow(
    window: DateRange,
    data_path: Path,
    eval_path: Path,
    work_dir: Path,
    max_segment_drop: float,
) -> PipelineRun:
    """A Prefect flow wrapping the steps as tasks: `ingest` with retries, every argument a flow
    parameter. Builds the same file adapters as `pipeline.main` from the paths and runs the same
    steps with `steps.train`. Import `prefect` lazily inside the module's functions, not at import
    time, so the package imports without the extra. Deployment on a schedule is described in the
    README."""
    raise NotImplementedError
