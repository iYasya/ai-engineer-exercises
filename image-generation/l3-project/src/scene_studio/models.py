"""Data models shared by the whole service. Images are Pillow images; masks are mode "L"."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field


class Mode(StrEnum):
    INPAINT = "inpaint"
    CONTROLNET = "controlnet"


class GenerationParams(BaseModel):
    """Everything that, together with the inputs, determines the output image."""

    mode: Mode = Mode.INPAINT
    num_inference_steps: int = Field(gt=0)
    guidance_scale: float = Field(ge=0)
    strength: float = Field(gt=0, le=1.0)
    scheduler: str
    seed: int
    controlnet_conditioning_scale: float | None = None


class ModelRef(BaseModel):
    """A model pinned to a revision (commit hash), never to a moving branch like `main`."""

    repo_id: str
    revision: str
    lora_repo_id: str | None = None
    lora_revision: str | None = None
    lora_scale: float = 1.0


class SceneRequest(BaseModel):
    """API input. `mask` convention: 255 = background to regenerate, 0 = product pixels to keep."""

    scene_prompt: str = Field(min_length=1)
    params: GenerationParams
    model: ModelRef


class SafetyVerdict(BaseModel):
    allowed: bool
    category: str | None = None  # set when blocked, e.g. "violence"
    score: float = 0.0


class GenerationRecord(BaseModel):
    """Stored per image: enough to reproduce it in the same environment."""

    image_id: str
    created_at: datetime
    scene_prompt: str
    params: GenerationParams
    model: ModelRef
    input_sha256: str
    mask_sha256: str
    output_sha256: str
    environment: dict[str, str]  # e.g. torch / diffusers versions, device, dtype


class BlockedEvent(BaseModel):
    """Logged when the safety gate blocks a prompt or an image."""

    stage: str  # "prompt" or "image"
    category: str | None
    detail: str
    at: datetime


class ConfigReport(BaseModel):
    """One row of the comparison report. Prices are inputs, never defaults."""

    name: str
    n_images: int
    latency_p50_s: float
    latency_p95_s: float
    cost_per_image: float
    clip_score_mean: float
