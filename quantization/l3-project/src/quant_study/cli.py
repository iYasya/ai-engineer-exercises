"""One command reproduces everything: `uv run quant-study plan.json examples.jsonl`."""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from quant_study.backend import ServingBackend


def run_study(plan_path: Path, examples_path: Path, out_dir: Path, backend: ServingBackend) -> Path:
    """Load and validate the plan, measure performance, evaluate quality, write `report.md`
    (and the raw rows as JSON) into `out_dir`, and return the report path. Deterministic given
    the same backend and inputs; no network."""
    raise NotImplementedError


def make_vllm_backend() -> ServingBackend:
    """Build the real vLLM-backed `ServingBackend`. Import vLLM lazily inside this function so
    the package imports without the `gpu` extra. Raises a clear `RuntimeError` when it is
    missing."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point: parse `plan`, `examples`, `--out`; run with the real backend; exit code 0/1."""
    raise NotImplementedError
