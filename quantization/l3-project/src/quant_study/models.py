"""Shared data types of the study. Plain data, no behaviour to implement here."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

from pydantic import BaseModel, ConfigDict

Precision = Literal["bf16", "int8", "fp8", "int4"]
QuantMethod = Literal["none", "bitsandbytes", "gptq", "awq", "fp8-dynamic"]


class VllmConfig(BaseModel):
    """The serving config. It must be identical for every variant of one study."""

    model_config = ConfigDict(frozen=True)

    max_model_len: int
    gpu_memory_utilization: float
    kv_cache_dtype: str = "auto"
    seed: int = 0
    extra_args: tuple[str, ...] = ()


class Variant(BaseModel):
    """One quantization variant: where the checkpoint is and how it was produced."""

    model_config = ConfigDict(frozen=True)

    name: str
    precision: Precision
    method: QuantMethod
    model_path: str  # local directory or Hugging Face repo id
    calibration_samples: int = 0  # 0 for bf16 and for data-free methods


class StudyPlan(BaseModel):
    """The whole study: base model, variants (baseline first) and one shared serving config."""

    model_config = ConfigDict(frozen=True)

    base_model: str
    task: str
    variants: tuple[Variant, ...]
    vllm: VllmConfig
    quality_threshold: (
        float  # max allowed absolute accuracy drop vs the baseline per segment (class); 0.02 = 2 pp
    )
    load_concurrency: int  # requests in flight during every variant's load test
    ppl_context_len: int  # perplexity window, same for every variant
    ppl_stride: int  # perplexity window step, 0 < stride <= context_len


@dataclass(frozen=True)
class ServerInfo:
    """What a started server reports at startup (parsed from the vLLM log)."""

    weights_gib: float
    kv_cache_tokens: int
    max_concurrency: float  # "Maximum concurrency for N tokens per request: X.XXx"


@dataclass(frozen=True)
class LoadResult:
    """Outcome of one load-test run against a started server."""

    latencies_s: tuple[float, ...]  # end-to-end, one per request
    output_tokens: int
    wall_time_s: float


@dataclass(frozen=True)
class PerformanceRow:
    """One row of the performance table."""

    variant: str
    gpu_memory_gib: float
    max_concurrency: float
    throughput_tok_s: float
    p50_latency_s: float


@dataclass(frozen=True)
class EvalExample:
    """One domain eval example. `segment` is the ag_news class."""

    id: str
    segment: str
    prompt: str
    reference: str


@dataclass(frozen=True)
class SegmentQuality:
    segment: str
    n: int
    score: float  # in [0, 1]
    perplexity: float | None = None


@dataclass
class QualityRow:
    """Quality of one variant on the domain eval, overall and per segment."""

    variant: str
    overall: float
    perplexity: float
    by_segment: list[SegmentQuality] = field(default_factory=list)


@dataclass(frozen=True)
class Recommendation:
    variant: str
    quality_drop: float  # relative to the baseline
    rationale: str
