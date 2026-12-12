"""Shared data types. No GPU price/spec defaults: the learner fills GPU numbers from a datasheet."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum


class Dtype(Enum):
    """Storage type. Values are names (not byte sizes) so that equal-width dtypes such as BF16 and
    FP16 stay distinct members instead of becoming enum aliases."""

    FP32 = "fp32"
    BF16 = "bf16"
    FP16 = "fp16"
    FP8 = "fp8"
    INT8 = "int8"
    INT4 = "int4"

    @property
    def bytes_per_element(self) -> float:
        """Bytes per element; int4 is half a byte."""
        return _BYTES_PER_ELEMENT[self]


_BYTES_PER_ELEMENT: dict[Dtype, float] = {
    Dtype.FP32: 4.0,
    Dtype.BF16: 2.0,
    Dtype.FP16: 2.0,
    Dtype.FP8: 1.0,
    Dtype.INT8: 1.0,
    Dtype.INT4: 0.5,
}


@dataclass(frozen=True, slots=True)
class ModelConfig:
    """The fields of a Hugging Face `config.json` the calculator needs."""

    name: str
    num_params: int
    num_layers: int
    num_attention_heads: int
    num_key_value_heads: int  # == num_attention_heads for MHA, fewer for GQA, 1 for MQA
    head_dim: int
    max_position_embeddings: int


@dataclass(frozen=True, slots=True)
class GpuSpec:
    """One GPU from its datasheet. Fill every field yourself; there are no defaults."""

    name: str
    vram_bytes: int
    mem_bandwidth_bytes_per_s: float
    peak_flops: float  # for the dtype you compute in, FLOP/s


@dataclass(frozen=True, slots=True)
class FitRequest:
    model: ModelConfig
    gpu: GpuSpec
    weight_dtype: Dtype
    kv_dtype: Dtype
    context_length: int  # tokens per sequence
    concurrency: int  # simultaneous sequences
    # share of VRAM kept free for activations, the CUDA context (seen in nvidia-smi, not in
    # max_memory_allocated) and fragmentation
    headroom_fraction: float


@dataclass(frozen=True, slots=True)
class FitReport:
    """All sizes are per GPU after tensor-parallel sharding."""

    weights_bytes: int
    kv_cache_bytes: int
    headroom_bytes: int
    total_bytes: int
    fits: bool
    min_tensor_parallel: int | None  # None when no degree up to `max_tp` fits
    decode_tokens_per_s_upper_bound: float


@dataclass(frozen=True, slots=True)
class MeasuredRun:
    """What `torch.cuda.max_memory_allocated()` reported for one real model."""

    model_name: str
    peak_allocated_bytes: int
    context_length: int
    concurrency: int


@dataclass(frozen=True, slots=True)
class Comparison:
    model_name: str
    forecast_bytes: int
    measured_bytes: int
    gap_bytes: int  # measured - forecast, signed
    gap_fraction: float  # gap_bytes / measured_bytes
