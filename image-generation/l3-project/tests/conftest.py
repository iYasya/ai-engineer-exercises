"""Fixtures: a 64x64 product photo (a bright square "product" on a grey background), a mask that
keeps the square (0) and regenerates the rest (255), a request and a wired service on fakes."""

from __future__ import annotations

import numpy as np
import pytest
from PIL import Image

from scene_studio.fakes import (
    FakeInpainter,
    FixedClock,
    KeywordSafety,
    MemoryBlockLog,
    MemoryStore,
)
from scene_studio.models import GenerationParams, ModelRef, SceneRequest
from scene_studio.safety import SafetyGate
from scene_studio.service import SceneService


@pytest.fixture
def photo() -> Image.Image:
    arr = np.full((64, 64, 3), 120, dtype=np.uint8)
    arr[16:48, 16:48] = (250, 40, 40)
    return Image.fromarray(arr, "RGB")


@pytest.fixture
def mask() -> Image.Image:
    arr = np.full((64, 64), 255, dtype=np.uint8)
    arr[16:48, 16:48] = 0
    return Image.fromarray(arr, "L")


@pytest.fixture
def request_() -> SceneRequest:
    return SceneRequest(
        scene_prompt="on a marble kitchen counter, morning light",
        params=GenerationParams(
            num_inference_steps=30, guidance_scale=7.0, strength=0.9, scheduler="euler", seed=42
        ),
        model=ModelRef(repo_id="example/sdxl-inpainting", revision="0" * 40),
    )


@pytest.fixture
def block_log() -> MemoryBlockLog:
    return MemoryBlockLog()


@pytest.fixture
def store() -> MemoryStore:
    return MemoryStore()


@pytest.fixture
def service(store: MemoryStore, block_log: MemoryBlockLog) -> SceneService:
    clock = FixedClock()
    gate = SafetyGate(KeywordSafety(), block_log, clock)
    return SceneService(FakeInpainter(), gate, store, clock)
