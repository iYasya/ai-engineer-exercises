"""General-ability regression: did tuning cost something on a public benchmark?"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol

BENCHMARK_LIMIT = 200  # the project runs the harness with `--limit 200`


class BenchmarkRunner(Protocol):
    """Runs one lm-evaluation-harness task on at most `limit` examples (`--limit`) and returns its
    headline score in [0, 1]."""

    def run(self, model_args: str, task: str, limit: int) -> float: ...


@dataclass(frozen=True)
class BenchmarkDelta:
    task: str
    base_score: float
    tuned_score: float

    @property
    def delta(self) -> float:
        return self.tuned_score - self.base_score


class LmEvalRunner:
    """`BenchmarkRunner` over `lm_eval.simple_evaluate` (import it inside `run`).

    `model_args` is the harness string, for example the base id plus `peft=<adapter_dir>` for
    the tuned model. Needs the `bench` and `train` extras and a GPU: marked `gpu`."""

    def run(self, model_args: str, task: str, limit: int) -> float:
        """Return the task's primary metric, evaluated with `limit=limit`.

        Raises `KeyError` if the harness result has no entry for `task`."""
        raise NotImplementedError


def measure_regression(
    runner: BenchmarkRunner,
    base_model: str,
    adapter_dir: Path,
    tasks: list[str],
    limit: int = BENCHMARK_LIMIT,
) -> list[BenchmarkDelta]:
    """Run each task on the base model and on base + adapter, same harness settings, and pair
    the scores. `tasks` are `ifeval` or `mmlu` in the project; every run gets `limit`.
    Raises `ValueError` for an empty `tasks` or a missing `adapter_dir`."""
    raise NotImplementedError


def render_regression(deltas: list[BenchmarkDelta]) -> str:
    """Markdown table (columns task, base, tuned, delta) for the project report; deltas are
    signed and the biggest loss comes first."""
    raise NotImplementedError
