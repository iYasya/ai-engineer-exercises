"""Study plan loading and validation."""

from __future__ import annotations

from pathlib import Path

from quant_study.models import StudyPlan


def load_plan(path: Path) -> StudyPlan:
    """Read a JSON plan file into a `StudyPlan`.

    Raises `ValueError` (not a pydantic error leaking through) with a readable message when the
    file is missing, is not valid JSON or does not match the model; and when `validate_plan` fails.
    """
    raise NotImplementedError


def validate_plan(plan: StudyPlan) -> None:
    """Enforce the study rules; raise `ValueError` naming the broken rule.

    - at least three variants with distinct names;
    - the first variant is the bf16 baseline (`precision == "bf16"`, `method == "none"`);
    - at least one int8-or-FP8 variant and one int4 variant (GPTQ or AWQ);
    - every non-bf16 data-dependent variant (GPTQ, AWQ) records 256-512 calibration samples;
    - `quality_threshold` is in (0, 1);
    - `load_concurrency >= 1`; `0 < ppl_stride <= ppl_context_len <= vllm.max_model_len`.
    The serving config is a single `VllmConfig` on the plan, so all variants share it by design.
    """
    raise NotImplementedError
