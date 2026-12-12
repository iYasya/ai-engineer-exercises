from __future__ import annotations

from collections.abc import Callable, Sequence

from retrain_pipeline.config import PipelineConfig
from retrain_pipeline.models import Model, PipelineRun, RawRow
from retrain_pipeline.protocols import DataSource, ModelRegistry, StepStore

STEP_ORDER: tuple[str, ...] = ("ingest", "validate", "train", "evaluate", "register")


def run_pipeline(
    config: PipelineConfig,
    source: DataSource,
    registry: ModelRegistry,
    store: StepStore,
    eval_rows: Sequence[RawRow],
    sleep: Callable[[float], None],
    train_fn: Callable[[Sequence[RawRow], int], Model],
    only: str | None = None,
) -> PipelineRun:
    """Run ingest -> validate -> train -> evaluate -> register.

    - `train_fn(rows, config.seed)` is the train step: `steps.train` in the CLI and the flow;
      tests pass `conftest.scripted_train`, so the default test run needs no `ml` extra.
    - Every step is keyed in `store` by `(step, content_hash(inputs))` (the train key includes
      `config.seed`); a step whose key is present is reported `SKIPPED_CACHED` and not executed
      (idempotent, rerunnable). A step that runs saves its output with `store.put`.
    - `only` runs just that step, loading its inputs with `store.load` from the keys of the steps
      before it; a missing input raises `LookupError`, an unknown name raises `ValueError`.
    - `ValidationFailed` stops the run: the step is `FAILED`, nothing is trained or registered.
    - The gate (`gate.evaluate_gate`) compares against `config.champion_alias`; when it fails
      nothing is registered, `registered_version` is None and `PipelineRun.gate` carries the report.
    - On success register the model, then move the champion alias to it.
    - Running twice with unchanged data registers nothing new.
    """
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """The one command: `python -m retrain_pipeline.pipeline --start YYYY-MM-DD --end YYYY-MM-DD
    --data rows.csv --eval eval.csv [--only STEP] [--work-dir .pipeline]`.

    Builds `adapters.CsvDataSource`, `adapters.FileModelRegistry` and `adapters.FileStepStore`
    (under the work dir), reads the fixed eval set, calls `run_pipeline` with `time.sleep` and
    `steps.train` (needs the `ml` extra), prints
    the step table and, when the gate fails, `gate.render_report`. Exit code 0 when the model was
    registered or every step was cached, 1 when the gate rejected the candidate, 2 for bad
    arguments or `ValidationFailed`. The gate threshold comes from `--max-segment-drop` (no
    default)."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
