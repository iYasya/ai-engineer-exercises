"""Latency and throughput metrics from `RequestResult`s. All pure functions."""

from __future__ import annotations

from collections.abc import Sequence

from inference_report.models import RequestResult, Slo


def percentile(values: Sequence[float], q: float) -> float:
    """Linear-interpolation percentile, q in [0, 100]. Raises ValueError on empty input or bad q."""
    raise NotImplementedError


def ttft(result: RequestResult) -> float:
    """Seconds from arrival to the first token. Raises ValueError if the request has no tokens."""
    raise NotImplementedError


def tpot(result: RequestResult) -> float | None:
    """Mean time per output token after the first, within this request.

    None when the request has fewer than 2 tokens.
    """
    raise NotImplementedError


def inter_token_latencies(result: RequestResult) -> list[float]:
    """Gaps between consecutive tokens of one request (empty for fewer than 2 tokens)."""
    raise NotImplementedError


def meets_slo(result: RequestResult, slo: Slo) -> bool:
    """True if the request has no error, its TTFT <= `slo.ttft_s` and its worst ITL <= `slo.itl_s`.

    Decide and document whether the ITL bound is checked per gap or on the request's p99.
    """
    raise NotImplementedError


def output_throughput(results: Sequence[RequestResult]) -> float:
    """Output tokens per second over the run: first arrival to last token."""
    raise NotImplementedError


def goodput(results: Sequence[RequestResult], slo: Slo) -> float:
    """Requests per second that meet `slo`, over the same wall time as `output_throughput`."""
    raise NotImplementedError


def cost_per_1m_output_tokens(throughput_tok_s: float, gpu_hour_price: float) -> float:
    """Price of generating 1M output tokens at `throughput_tok_s` on a GPU billed per hour.

    Raises ValueError when throughput is not positive.
    """
    raise NotImplementedError
