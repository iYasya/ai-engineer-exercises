"""Producing the int8/FP8/int4 checkpoints with LLM Compressor (needs the `gpu` extra).

`uv run quant-study-quantize plan.json calibration.jsonl` writes the checkpoint of every variant
that needs one to its `model_path`, which `quant-study` then serves: two commands reproduce
the whole study.
"""

from __future__ import annotations

from collections.abc import Sequence
from pathlib import Path

from quant_study.models import Variant

CALIBRATION_MIN = 256
CALIBRATION_MAX = 512


def select_calibration(texts: Sequence[str], n: int, seed: int) -> list[str]:
    """Pick `n` distinct calibration texts deterministically for `seed` (same inputs, same list,
    in a stable order). Calibration data must not overlap the domain eval: pass texts that are
    not eval prompts. `ValueError` when `n` is outside [`CALIBRATION_MIN`, `CALIBRATION_MAX`]
    or there are fewer than `n` distinct texts. Pure; no LLM Compressor needed."""
    raise NotImplementedError


def quantize_variant(
    base_model: str, variant: Variant, calibration: Sequence[str], out_dir: Path
) -> Path:
    """Quantize `base_model` into the checkpoint `variant` describes and save it (model and
    tokenizer) to `out_dir` (the variant's `model_path`); return that directory.

    Recipe per `variant.method` (names as of llmcompressor 0.15 / compressed-tensors 0.20):
    GPTQ -> `GPTQModifier(scheme="W4A16", targets="Linear", ignore=["lm_head"])` from
    `llmcompressor.modifiers.quantization`; AWQ -> two modifiers, `AWQModifier()` from
    `llmcompressor.modifiers.transform.awq` (it only rescales weights) followed by
    `QuantizationModifier(scheme="W4A16_ASYM", ...)` that actually quantizes;
    `fp8-dynamic` -> `QuantizationModifier(scheme="FP8_DYNAMIC", ...)` (data-free). Apply with
    `from llmcompressor import oneshot`: `oneshot(model=..., dataset=..., recipe=...,
    num_calibration_samples=..., max_seq_length=...)`, then save the returned model and the
    tokenizer with `save_pretrained(out_dir, save_compressed=True)`.
    Validate before importing anything heavy, so the errors are testable without the extra:
    `ValueError` for `method` `none` or `bitsandbytes` (nothing to produce: vLLM quantizes
    bitsandbytes on load) and when a data-dependent method gets a calibration set whose size is
    not `variant.calibration_samples`. Import `llmcompressor` lazily inside this function and
    raise `RuntimeError` when the `gpu` extra is missing."""
    raise NotImplementedError


def main(argv: Sequence[str] | None = None) -> int:
    """Entry point `quant-study-quantize`: parse `plan`, `calibration` (JSONL with a `text`
    field) and `--seed`; for every variant that needs a checkpoint, `select_calibration` with
    `variant.calibration_samples` and `quantize_variant` into `Path(variant.model_path)`.
    Exit 0 on success, 1 when a variant fails, 2 on bad arguments."""
    raise NotImplementedError
