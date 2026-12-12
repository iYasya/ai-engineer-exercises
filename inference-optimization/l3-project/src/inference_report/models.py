"""Data shapes shared by the harness, the metrics and the report. All times are seconds."""

from __future__ import annotations

from pydantic import BaseModel, Field


class LengthDistribution(BaseModel):
    """Input/output token lengths resembling production.

    Fill the numbers from your real workload (or a dataset such as ShareGPT); there are no
    defaults on purpose. Lengths are drawn from a log-normal with the given median and sigma,
    clipped to [min, max].
    """

    input_median: int = Field(gt=0)
    input_sigma: float = Field(ge=0)
    input_min: int = Field(gt=0)
    input_max: int = Field(gt=0)
    output_median: int = Field(gt=0)
    output_sigma: float = Field(ge=0)
    output_min: int = Field(gt=0)
    output_max: int = Field(gt=0)
    shared_prefix_tokens: int = Field(ge=0)
    """Tokens of the shared system prompt (2k in the project; what prefix caching can reuse)."""
    shared_prefix_fraction: float = Field(ge=0, le=1)
    """Share of requests that start with the shared system prompt ("part of the requests"); the
    others get `RequestSpec.shared_prefix_tokens == 0`."""


class Slo(BaseModel):
    """Explicit latency targets; a request meets the SLO only if it meets all of them."""

    ttft_s: float = Field(gt=0)
    itl_s: float = Field(gt=0)


# The project's SLO from the task text: p95 TTFT <= 2 s and p95 ITL <= 100 ms. Tests use their own
# fixture values (see `tests/conftest.py`), so this constant is the one for the real report.
PROJECT_SLO = Slo(ttft_s=2.0, itl_s=0.1)


class RequestSpec(BaseModel):
    request_id: int
    input_tokens: int
    output_tokens: int
    shared_prefix_tokens: int  # 0 for a request without the shared system prompt


class RequestResult(BaseModel):
    """Timings of one request on an absolute clock shared by the whole run."""

    request_id: int
    output_tokens: int
    arrival_s: float
    token_times_s: list[float]
    """Absolute time each output token arrived, in order; the first one defines TTFT."""
    error: str | None = None


class ServerConfig(BaseModel):
    """One benchmarked configuration: the baseline or one optimization."""

    name: str
    vllm_args: dict[str, str]
    """CLI flags as passed to `vllm serve`, e.g. {"--enable-prefix-caching": ""}."""
    gpu_hour_price: float = Field(gt=0)
    """Price of one GPU-hour times the GPU count of this config; the learner fills it in."""


class ConfigReport(BaseModel):
    """One row of the report."""

    config: ServerConfig
    request_rate: float
    ttft_p95_s: float
    itl_p95_s: float
    output_throughput_tok_s: float
    goodput_req_s: float
    cost_per_1m_output_tokens: float
