"""Fakes for `ReplyGenerator`, `ReplyScorer`, `PairJudge` and `Tracker`."""

from __future__ import annotations

from collections.abc import Callable, Mapping, Sequence
from typing import TYPE_CHECKING

from preference_tuning.models import Message, Verdict

if TYPE_CHECKING:
    from preference_tuning.train import DPORunConfig, StepLogger, TrlRecord


class FakeGenerator:
    """Returns scripted replies per last user message; `generate` cycles through the list."""

    def __init__(self, replies: Mapping[str, Sequence[str]], model_id: str = "fake-sft") -> None:
        self.model_id = model_id
        self._replies = {k: list(v) for k, v in replies.items()}
        self.calls: list[tuple[str, int, int]] = []  # (last user text, n, seed)

    def generate(self, prompt: list[Message], n: int, *, seed: int) -> list[str]:
        key = prompt[-1].content
        self.calls.append((key, n, seed))
        pool = self._replies[key]
        if not pool:
            raise ValueError(f"no scripted replies for {key!r}")
        return [pool[(seed + i) % len(pool)] for i in range(n)]


class FakeScorer:
    """Scores a reply with a plain function of its text (default: its length)."""

    def __init__(
        self, fn: Callable[[str], float] | None = None, description: str = "fake-scorer"
    ) -> None:
        self.description = description
        self._fn = fn or (lambda text: float(len(text)))

    def score(self, prompt: list[Message], reply: str) -> float:
        return self._fn(reply)


class FakeJudge:
    """Judges with a plain function of `(first, second)`; defaults to preferring the longer reply.
    Pass `always_first=True` to simulate a judge with maximal position bias."""

    def __init__(
        self,
        fn: Callable[[str, str], Verdict] | None = None,
        *,
        always_first: bool = False,
    ) -> None:
        self._fn = fn or _prefer_longer
        self._always_first = always_first
        self.calls: list[tuple[str, str]] = []

    def compare(self, prompt: list[Message], first: str, second: str) -> Verdict:
        self.calls.append((first, second))
        return "a" if self._always_first else self._fn(first, second)


def _prefer_longer(first: str, second: str) -> Verdict:
    if len(first) == len(second):
        return "tie"
    return "a" if len(first) > len(second) else "b"


class InMemoryTracker:
    """Keeps runs, metrics and artifacts in dicts so tests can assert on them."""

    def __init__(self) -> None:
        self.params: dict[str, dict[str, str | int | float]] = {}
        self.metrics: dict[str, list[tuple[int, dict[str, float]]]] = {}
        self.artifacts: dict[str, list[str]] = {}
        self.ended: set[str] = set()

    def start_run(self, name: str, params: dict[str, str | int | float]) -> str:
        run_id = f"run-{len(self.params) + 1}-{name}"
        self.params[run_id] = dict(params)
        self.metrics[run_id] = []
        self.artifacts[run_id] = []
        return run_id

    def log_metrics(self, run_id: str, metrics: dict[str, float], step: int) -> None:
        self.metrics[run_id].append((step, dict(metrics)))

    def log_artifact(self, run_id: str, path: str) -> None:
        self.artifacts[run_id].append(path)

    def end_run(self, run_id: str) -> None:
        self.ended.add(run_id)


class FakeDpoBackend:
    """`DpoBackend` that replays scripted log steps instead of training. With `fail_after` set,
    it raises `RuntimeError` after emitting that many steps (to test that the run is ended)."""

    def __init__(
        self,
        logs: Sequence[Mapping[str, float]] = (),
        *,
        adapter_dir: str = "outputs/adapter",
        fail_after: int | None = None,
    ) -> None:
        self._logs = [dict(m) for m in logs]
        self._adapter_dir = adapter_dir
        self._fail_after = fail_after
        self.calls: list[tuple[DPORunConfig, list[TrlRecord]]] = []

    def train(self, config: DPORunConfig, records: list[TrlRecord], on_log: StepLogger) -> str:
        self.calls.append((config, list(records)))
        for step, metrics in enumerate(self._logs, start=1):
            if self._fail_after is not None and step > self._fail_after:
                break
            on_log(dict(metrics), step)
        if self._fail_after is not None:
            raise RuntimeError(f"scripted failure after {self._fail_after} steps")
        return self._adapter_dir
