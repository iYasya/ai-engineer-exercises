"""The serving side behind a Protocol, plus a deterministic fake engine (test infrastructure).

The live client talks to the OpenAI-compatible API of `vllm serve`; tests use `FakeEngine`.
"""

from __future__ import annotations

import heapq
from collections.abc import Callable
from typing import Protocol

import httpx2

from inference_report.models import RequestResult, RequestSpec


class StreamingClient(Protocol):
    async def generate(self, request: RequestSpec, arrival_s: float) -> RequestResult:
        """Send `request` at `arrival_s` (seconds on the run's clock) and return its timings.

        Server or network failures go into `RequestResult.error`; they do not raise.
        """
        ...


class FakeEngine:
    """Analytic stand-in for a vLLM server, already working.

    Prefill takes `prefill_s_per_token` per uncached input token, each decode step takes
    `decode_s_per_step`, and at most `max_num_seqs` requests run at once (others queue FIFO by
    arrival). `prefix_cache=True` makes the shared prefix free for every prefixed request after
    the first one that carried it (requests with `shared_prefix_tokens == 0` neither use nor
    warm it).
    No sleeping: all times are virtual. Call it in arrival order.
    It is stateful (busy slots, warm prefix): a second run on the same instance starts where the
    first one ended, so build a fresh engine for every run and every config.
    Requests whose id is in `fail_request_ids` return at once with `error` set and no tokens
    (they take no slot).
    """

    def __init__(
        self,
        *,
        prefill_s_per_token: float,
        decode_s_per_step: float,
        max_num_seqs: int,
        prefix_cache: bool = False,
        fail_request_ids: frozenset[int] = frozenset(),
    ) -> None:
        self._prefill = prefill_s_per_token
        self._decode = decode_s_per_step
        self._free_at = [0.0] * max_num_seqs
        heapq.heapify(self._free_at)
        self._prefix_cache = prefix_cache
        self._prefix_warm = False
        self._fail = fail_request_ids

    async def generate(self, request: RequestSpec, arrival_s: float) -> RequestResult:
        if request.request_id in self._fail:
            return RequestResult(
                request_id=request.request_id,
                output_tokens=0,
                arrival_s=arrival_s,
                token_times_s=[],
                error="injected failure",
            )
        start = max(arrival_s, heapq.heappop(self._free_at))
        cached = request.shared_prefix_tokens if self._prefix_cache and self._prefix_warm else 0
        if request.shared_prefix_tokens:
            self._prefix_warm = True
        first = start + (request.input_tokens - cached) * self._prefill + self._decode
        times = [first + i * self._decode for i in range(request.output_tokens)]
        heapq.heappush(self._free_at, times[-1] if times else first)
        return RequestResult(
            request_id=request.request_id,
            output_tokens=request.output_tokens,
            arrival_s=arrival_s,
            token_times_s=times,
        )


class VllmStreamClient:
    """Live client for `vllm serve` (marker `live`)."""

    def __init__(
        self,
        http: httpx2.AsyncClient,
        *,
        base_url: str,
        model: str,
        clock: Callable[[], float],
    ) -> None:
        """`clock` returns seconds on the run's clock (e.g. `time.monotonic() - run_start`);
        `arrival_s` and every recorded token time are on it."""
        self._http = http
        self._base_url = base_url
        self._model = model
        self._clock = clock

    async def generate(self, request: RequestSpec, arrival_s: float) -> RequestResult:
        """Stream a completion of exactly `request.output_tokens` tokens (`ignore_eos`) and
        record the arrival time of every streamed token. First sleeps until `clock()` reaches
        `arrival_s`. HTTP or stream failures go into `RequestResult.error`.

        One SSE chunk may carry several tokens (speculative decoding, stream buffering): count
        the tokens in each chunk (e.g. `stream_options` with `continuous_usage_stats`, or the
        token ids/logprobs it returns) and give every token of a chunk that chunk's arrival
        time, so `token_times_s` has one entry per output token and ITL shows the zero gaps
        inside a chunk."""
        raise NotImplementedError
