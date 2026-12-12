"""Fixtures: a fake generator, safety fakes, an in-memory store and a fixed clock.
Nothing here touches the network, a GPU or a model."""

from __future__ import annotations

from datetime import UTC, datetime
from pathlib import Path

import pytest

from ad_clips.generator import FakeVideoGenerator
from ad_clips.jobs import InMemoryJobStore
from ad_clips.models import ClipRequest, GenerationParams, Job
from ad_clips.safety import FakeImageAnalyzer, FakePromptModerator, InMemoryBlockLog

NOW = datetime(2026, 1, 1, 12, 0, tzinfo=UTC)


@pytest.fixture
def params() -> GenerationParams:
    return GenerationParams(
        num_frames=9,
        fps=8,
        height=16,
        width=16,
        num_inference_steps=2,
        guidance_scale=6.0,
        dtype="float32",
    )


@pytest.fixture
def generator() -> FakeVideoGenerator:
    return FakeVideoGenerator()


@pytest.fixture
def store() -> InMemoryJobStore:
    return InMemoryJobStore()


@pytest.fixture
def block_log() -> InMemoryBlockLog:
    return InMemoryBlockLog()


@pytest.fixture
def analyzers() -> tuple[FakeImageAnalyzer, FakePromptModerator]:
    return FakeImageAnalyzer(), FakePromptModerator()


@pytest.fixture
def output_dir(tmp_path: Path) -> Path:
    return tmp_path / "clips"


@pytest.fixture
def make_job() -> type[JobFactory]:
    return JobFactory


class JobFactory:
    @staticmethod
    def build(job_id: str = "j1", image: bytes = b"IMG", prompt: str = "slow pan") -> Job:
        return Job(
            id=job_id, request=ClipRequest(image=image, motion_prompt=prompt), created_at=NOW
        )
