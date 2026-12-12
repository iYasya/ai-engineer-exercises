"""Fixtures: a valid three-variant plan, synthetic eval examples and a deterministic backend."""

from __future__ import annotations

import pytest

from quant_study.backend import FakeBackend
from quant_study.models import EvalExample, StudyPlan, Variant, VllmConfig

SEGMENTS = ("World", "Sports", "Business", "Sci/Tech")  # the four ag_news classes


@pytest.fixture
def plan() -> StudyPlan:
    return StudyPlan(
        base_model="example/model-8b",
        task="ag_news 4-class classification",
        variants=(
            Variant(name="bf16", precision="bf16", method="none", model_path="example/model-8b"),
            Variant(name="fp8", precision="fp8", method="fp8-dynamic", model_path="out/fp8"),
            Variant(
                name="int4-awq",
                precision="int4",
                method="awq",
                model_path="out/awq",
                calibration_samples=512,
            ),
        ),
        vllm=VllmConfig(max_model_len=4096, gpu_memory_utilization=0.9),
        quality_threshold=0.02,
        load_concurrency=16,
        ppl_context_len=2048,
        ppl_stride=1024,
    )


@pytest.fixture
def examples() -> list[EvalExample]:
    return [
        EvalExample(id=f"e{i}", segment=SEGMENTS[i % 4], prompt=f"q{i}", reference=f"a{i}")
        for i in range(240)
    ]


@pytest.fixture
def backend(examples: list[EvalExample]) -> FakeBackend:
    return FakeBackend(
        answers={e.prompt: e.reference for e in examples},
        fidelity={"bf16": 1.0, "fp8": 0.99, "int4-awq": 0.9},
        gib={"bf16": 16.0, "fp8": 8.5, "int4-awq": 5.5},
    )
