"""Run a pipeline over a dataset and produce a `RunRecord`."""

from __future__ import annotations

from collections.abc import Callable

from rag_eval.models import Dataset, RunRecord, RunVersions
from rag_eval.ports import Judge, RagPipeline, TraceSink


def run_eval(
    dataset: Dataset,
    pipeline: RagPipeline,
    judge: Judge,
    versions: RunVersions,
    sink: TraceSink,
    *,
    now: Callable[[], str],
    run_id: str,
) -> RunRecord:
    """Evaluate every case. Per case: call the pipeline, store the trace (and keep its id), score,
    set PASSED/FAILED. An exception from the pipeline or judge marks the case ERROR with the
    message and never aborts the run; ERROR cases are excluded from `aggregates`.

    `aggregates` keys: recall_at_5, context_precision, faithfulness, answer_relevance,
    correct_refusal_rate, cost_per_query_usd, latency_p50_s, latency_p95_s, error_rate (means over
    the cases where a score applies). `versions.dataset` must equal `dataset.version`, otherwise
    `ValueError`."""
    raise NotImplementedError


def main(argv: list[str] | None = None) -> int:
    """CLI used by CI: `python -m rag_eval.runner --dataset data/dataset.jsonl
    --pipeline mypackage.rag:build --subset smoke|full --cache-dir .cache/responses
    --runs-dir runs --out runs/latest.json`.

    Loads and validates the dataset, picks `select_smoke` for `smoke`, builds the pipeline from
    the `module:factory` import path (the factory receives the `CachedModelClient`), builds an
    `LlmJudge` on the same cache, fills `RunVersions` (git sha from `store.git_sha`), runs
    `run_eval`, saves the record with `store.save_run` and copies it to `--out`. Exit code 0
    when the run finished (failed cases included), 2 for bad input or an invalid dataset; the
    gate, not this command, decides pass/fail."""
    raise NotImplementedError


if __name__ == "__main__":
    raise SystemExit(main())
