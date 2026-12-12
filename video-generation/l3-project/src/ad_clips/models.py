"""Data models shared by the API, worker, reproducibility check and report."""

from __future__ import annotations

from datetime import datetime
from enum import StrEnum

import numpy as np
from numpy.typing import NDArray
from pydantic import BaseModel, ConfigDict, Field

# One video frame: uint8 array of shape (height, width, 3), RGB.
Frame = NDArray[np.uint8]


class JobStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    BLOCKED = "blocked"  # rejected by the safety check, never generated


class GenerationParams(BaseModel):
    """Everything that, together with the model revision and seed, determines a clip."""

    model_config = ConfigDict(frozen=True)

    num_frames: int = Field(gt=0)
    fps: int = Field(gt=0)
    height: int = Field(gt=0)
    width: int = Field(gt=0)
    num_inference_steps: int = Field(gt=0)
    guidance_scale: float
    dtype: str  # for example "bfloat16"


class ClipRequest(BaseModel):
    """What the API accepts: an input image and a motion prompt."""

    image: bytes
    motion_prompt: str = Field(min_length=1)
    webhook_url: str | None = None
    consent_confirmed: bool = False  # the caller states that people in the image consented
    seed: int | None = None  # None means the service picks one and records it


class EnvironmentInfo(BaseModel):
    """The environment a clip was generated in; reproduction is only promised on the same one."""

    python: str
    library_versions: dict[str, str]  # for example {"torch": ..., "diffusers": ...}
    gpu: str | None
    dtype: str


class ClipMetadata(BaseModel):
    """Stored for every clip; enough to regenerate it (see `reproduce.py`)."""

    model_id: str
    model_revision: str  # a commit hash or a hosted API version, never "main"
    seed: int
    params: GenerationParams
    motion_prompt: str
    input_image_sha256: str
    environment: EnvironmentInfo
    generation_seconds: float
    peak_vram_bytes: int | None = None  # self-hosted configurations only


class GeneratedClip(BaseModel):
    """The output of a `VideoGenerator`."""

    model_config = ConfigDict(arbitrary_types_allowed=True)

    frames: list[Frame]
    metadata: ClipMetadata


class Job(BaseModel):
    """A queued unit of work; this is what must survive a worker restart."""

    id: str
    request: ClipRequest
    status: JobStatus = JobStatus.QUEUED
    created_at: datetime
    started_at: datetime | None = None
    finished_at: datetime | None = None
    attempts: int = 0
    error: str | None = None
    video_path: str | None = None
    metadata: ClipMetadata | None = None
