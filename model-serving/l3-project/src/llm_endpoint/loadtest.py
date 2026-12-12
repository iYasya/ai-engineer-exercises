"""Load test: TTFT under concurrency and the largest concurrency that keeps p95 within the SLO.

`uv run llm-loadtest --slo-p95-ttft-s 1 --max-error-rate 0.01 --candidates 1,2,4,8,16,32,64,128 ...`
runs it against the endpoint configured by `LLM_BASE_URL` / `LLM_API_KEY` / `LLM_MODEL`."""

from __future__ import annotations

from collections.abc import AsyncIterator, Awaitable, Callable, Sequence
from typing import Protocol

from openai import AsyncOpenAI

from llm_endpoint.models import RequestSample, Slo, StepResult, StepSummary

# Project defaults: p95 TTFT <= 1 s with < 1% errors, concurrency doubling from 1 to 128.
DEFAULT_SLO = Slo(p95_ttft_s=1.0, max_error_rate=0.01)
DEFAULT_CANDIDATES: tuple[int, ...] = (1, 2, 4, 8, 16, 32, 64, 128)


class TokenStreamer(Protocol):
    """Anything that streams one completion; the real one wraps `AsyncOpenAI` streaming
    chat completions, tests use `ScriptedStreamer`."""

    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]: ...


class OpenAIStreamer:
    """The real `TokenStreamer`: streams a chat completion from the endpoint through
    `AsyncOpenAI` (build it with `config.build_client`)."""

    def __init__(self, client: AsyncOpenAI, model: str) -> None:
        self._client = client
        self._model = model

    def stream(self, prompt: str, max_tokens: int) -> AsyncIterator[str]:
        """`client.chat.completions.create(model=..., messages=[user prompt], stream=True,
        max_tokens=max_tokens)` and yield each non-empty `choices[0].delta.content`.
        API errors propagate; `measure_request` turns them into error samples."""
        raise NotImplementedError


Clock = Callable[[], float]
"""Monotonic seconds, injected so tests need no real time."""

StepRunner = Callable[[int], Awaitable[StepResult]]
"""Runs one load step at the given concurrency."""


async def measure_request(
    streamer: TokenStreamer, prompt: str, max_tokens: int, clock: Clock, timeout_s: float
) -> RequestSample:
    """Time one streamed request: `ttft_s` is the delay to the first non-empty chunk, `total_s`
    the delay to the end, both read from `clock`. `timeout_s` is real (event-loop) time for the
    whole request, e.g. `asyncio.timeout`. Any exception or timeout expiry becomes a sample with
    `error` set (and `ttft_s=None` if no chunk arrived) instead of propagating; cancellation still
    propagates."""
    raise NotImplementedError


async def run_step(
    streamer: TokenStreamer,
    prompts: Sequence[str],
    concurrency: int,
    requests: int,
    max_tokens: int,
    clock: Clock,
    timeout_s: float,
) -> StepResult:
    """Send `requests` requests (prompts used round-robin) with at most `concurrency` in flight.
    `ValueError` for `concurrency < 1`, `requests < 1` or an empty `prompts`."""
    raise NotImplementedError


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolation percentile, `q` in [0, 100]. `ValueError` for empty input or
    out-of-range `q`. Document the method in the test that checks it."""
    raise NotImplementedError


def summarize(step: StepResult, slo: Slo) -> StepSummary:
    """Request count, p50 and p95 TTFT over successful samples, error rate over all
    samples, and whether both are within `slo`: p95 TTFT <= `p95_ttft_s` (inclusive) and error rate
    strictly below `max_error_rate` (< 1% with the default, so exactly 1% fails). A step with no
    successful sample never meets the SLO."""
    raise NotImplementedError


async def find_max_concurrency(
    run: StepRunner,
    slo: Slo = DEFAULT_SLO,
    candidates: Sequence[int] = DEFAULT_CANDIDATES,
) -> tuple[int | None, list[StepSummary]]:
    """Run `candidates` (ascending, unique; defaults `DEFAULT_CANDIDATES`, the doubling steps
    1, 2, 4 … 128, and `DEFAULT_SLO`, p95 TTFT <= 1 s and < 1% errors) in order and return the
    largest concurrency whose summary meets `slo`, plus every summary computed. Stop at the
    first failing candidate (higher load cannot recover). `None` when even the first candidate
    fails. `ValueError` for empty or non-ascending `candidates`."""
    raise NotImplementedError


def render_report(summaries: Sequence[StepSummary], slo: Slo, max_concurrency: int | None) -> str:
    """Markdown load-test report: the SLO, one table row per step with the columns
    `concurrency, requests, p50 TTFT, p95 TTFT, error rate` (plus a meets-SLO flag) in run
    order, and a closing line with the maximum concurrency within the SLO (or that none met
    it). Pure; the numbers in the rows are the evidence behind the answer."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point `llm-loadtest`: parse the SLO (`--slo-p95-ttft-s`, `--max-error-rate`,
    defaulting to `DEFAULT_SLO`), `--candidates` (default `DEFAULT_CANDIDATES`),
    `--requests-per-step`, `--max-tokens`, `--timeout-s` and a prompts file;
    build `OpenAIStreamer(build_client(settings_from_env(os.environ)), settings.model)`, run
    `find_max_concurrency` with `run_step` and `time.monotonic` as the clock, print
    `render_report`. Exit 0 when some concurrency meets the SLO, 1 when none does, 2 on bad
    arguments or missing environment."""
    raise NotImplementedError
