"""The serving boundary. Real vLLM sits behind `ServingBackend`; tests use `FakeBackend`."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Protocol

from quant_study.models import LoadResult, ServerInfo, Variant, VllmConfig


class ServingBackend(Protocol):
    """Starts one variant with the shared config and exposes generation and scoring."""

    def start(self, variant: Variant, config: VllmConfig) -> ServerInfo:
        """Start (or restart) the server for `variant`; return what the startup log reports."""
        ...

    def generate(self, prompts: Sequence[str]) -> list[str]:
        """Greedy completions (temperature 0), one per prompt, in order."""
        ...

    def token_logprobs(self, text: str, *, context_len: int, stride: int) -> list[float]:
        """Log-probabilities of each token of `text`, scored in windows of `context_len`
        advancing by `stride` (sliding-window perplexity). Every token is counted once."""
        ...

    def load_test(self, prompts: Sequence[str], *, concurrency: int) -> LoadResult:
        """Send `prompts` with `concurrency` requests in flight; time each request."""
        ...

    def stop(self) -> None: ...


class FakeBackend:
    """Deterministic in-memory backend (test infrastructure, already working).

    Each variant has a `fidelity` in [0, 1]: `generate` returns the reference-like answer
    `answers[prompt]` when a stable hash of (variant, prompt) falls under it, otherwise a wrong
    string. Higher fidelity also gives higher log-probabilities. Memory, concurrency and latency are
    fixed per variant so reports are reproducible. Real vLLM is never started.

    Recorded for tests: `started` holds every `(variant name, config)` passed to `start`,
    `stop_calls` counts `stop`, `scoring_windows` holds every `(context_len, stride)` passed to
    `token_logprobs`, `load_tests` holds every `(variant name, concurrency)` passed to `load_test`
    (also when it then fails). Variants named in `fail_load_test` raise `RuntimeError` from
    `load_test`.
    """

    def __init__(
        self,
        answers: dict[str, str],
        fidelity: dict[str, float],
        gib: dict[str, float],
        fail_load_test: frozenset[str] = frozenset(),
    ) -> None:
        self._answers = answers
        self._fidelity = fidelity
        self._gib = gib
        self._fail_load_test = fail_load_test
        self._current: Variant | None = None
        self.started: list[tuple[str, VllmConfig]] = []
        self.stop_calls = 0
        self.scoring_windows: list[tuple[int, int]] = []
        self.load_tests: list[tuple[str, int]] = []

    def start(self, variant: Variant, config: VllmConfig) -> ServerInfo:
        self._current = variant
        self.started.append((variant.name, config))
        gib = self._gib[variant.name]
        tokens = int((80.0 - gib) * 10_000)
        return ServerInfo(
            weights_gib=gib,
            kv_cache_tokens=tokens,
            max_concurrency=tokens / config.max_model_len,
        )

    def _variant(self) -> Variant:
        if self._current is None:
            raise RuntimeError("backend not started")
        return self._current

    def _unit(self, key: str) -> float:
        digest = hashlib.sha256(f"{self._variant().name}|{key}".encode()).digest()
        return int.from_bytes(digest[:4], "big") / 2**32

    def generate(self, prompts: Sequence[str]) -> list[str]:
        fidelity = self._fidelity[self._variant().name]
        return [self._answers[p] if self._unit(p) < fidelity else "wrong answer" for p in prompts]

    def token_logprobs(self, text: str, *, context_len: int, stride: int) -> list[float]:
        self.scoring_windows.append((context_len, stride))
        fidelity = self._fidelity[self._variant().name]
        return [-(1.0 + (1.0 - fidelity) * 2.0)] * max(1, len(text.split()))

    def load_test(self, prompts: Sequence[str], *, concurrency: int) -> LoadResult:
        name = self._variant().name
        self.load_tests.append((name, concurrency))
        if name in self._fail_load_test:
            raise RuntimeError(f"load test failed for {name}")
        gib = self._gib[name]
        per_request = 0.5 + gib / 100.0
        latencies = tuple(per_request * (1 + i % 3 / 10) for i in range(len(prompts)))
        return LoadResult(
            latencies_s=latencies,
            output_tokens=64 * len(prompts),
            wall_time_s=sum(latencies) / max(1, concurrency),
        )

    def stop(self) -> None:
        self.stop_calls += 1
        self._current = None
