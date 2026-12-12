"""Video generators behind one Protocol. Real ones are `gpu` / `live`, never run by default."""

from __future__ import annotations

import hashlib
import time
from typing import Protocol

import numpy as np

from ad_clips.models import (
    ClipMetadata,
    EnvironmentInfo,
    Frame,
    GeneratedClip,
    GenerationParams,
)


class VideoGenerator(Protocol):
    """Turns an image and a motion prompt into frames plus the metadata that reproduces them."""

    def generate(
        self, image: bytes, motion_prompt: str, seed: int, params: GenerationParams
    ) -> GeneratedClip:
        """Generate a clip. Must be deterministic for the same inputs in the same environment.

        Raises:
            GenerationError: the backend failed (out of memory, API error, ...).
        """
        ...


class GenerationError(Exception):
    """A backend failed to generate a clip."""


class FakeVideoGenerator:
    """Deterministic fake (test infrastructure, already working).

    Frame i is derived from `sha256(image) + seed`, so the same inputs give identical frames and
    a different seed gives different ones. `delay` sleeps before returning (for timeout tests);
    `fail_next(n)` makes the next n calls raise `GenerationError`.
    """

    def __init__(self, model_id: str = "fake/video", delay: float = 0.0) -> None:
        self.model_id = model_id
        self.delay = delay
        self.calls = 0
        self._failures = 0

    def fail_next(self, n: int = 1) -> None:
        self._failures = n

    def generate(
        self, image: bytes, motion_prompt: str, seed: int, params: GenerationParams
    ) -> GeneratedClip:
        self.calls += 1
        if self._failures > 0:
            self._failures -= 1
            raise GenerationError("fake failure")
        started = time.perf_counter()
        if self.delay:
            time.sleep(self.delay)
        digest = hashlib.sha256(image).digest()
        base = (int.from_bytes(digest[:4], "big") ^ seed) % 2**64  # any int seed works
        rng = np.random.default_rng(base)
        first = rng.integers(0, 256, (params.height, params.width, 3), dtype=np.uint8)
        frames: list[Frame] = []
        for i in range(params.num_frames):
            drift = np.uint8(i % 256)  # small, smooth change between neighbouring frames
            frames.append((first.astype(np.uint16) + drift).clip(0, 255).astype(np.uint8))
        metadata = ClipMetadata(
            model_id=self.model_id,
            model_revision="fake-rev-1",
            seed=seed,
            params=params,
            motion_prompt=motion_prompt,
            input_image_sha256=digest.hex(),
            environment=EnvironmentInfo(
                python="3.12", library_versions={}, gpu=None, dtype=params.dtype
            ),
            generation_seconds=time.perf_counter() - started,
        )
        return GeneratedClip(frames=frames, metadata=metadata)


class DiffusersGenerator:
    """Open model on an own GPU via diffusers (LTX-Video, `LTXImageToVideoPipeline`, as in task 4).

    Needs the `gpu` extra; import torch and diffusers lazily inside methods so that importing this
    module works without them.
    """

    def __init__(
        self,
        model_id: str,
        revision: str,
        *,
        enable_vae_tiling: bool = False,
        enable_cpu_offload: bool = False,
    ) -> None:
        """Store the configuration only; do not load weights here.

        `revision` is required and must be a pinned commit hash (it ends up in `ClipMetadata`).
        """
        raise NotImplementedError

    def generate(
        self, image: bytes, motion_prompt: str, seed: int, params: GenerationParams
    ) -> GeneratedClip:
        """Run the pipeline with `torch.Generator(...).manual_seed(seed)`.

        Fills `generation_seconds` and `peak_vram_bytes` (reset the CUDA peak counter before the
        run) and `EnvironmentInfo` from the real environment. Raises `GenerationError` on failure.
        """
        raise NotImplementedError


class HostedApiGenerator:
    """A hosted video API behind the same Protocol (pick a vendor; calls need credentials)."""

    def __init__(self, api_key: str, model_id: str, api_version: str) -> None:
        raise NotImplementedError

    def generate(
        self, image: bytes, motion_prompt: str, seed: int, params: GenerationParams
    ) -> GeneratedClip:
        """Submit, poll and download. `peak_vram_bytes` stays None; `model_revision` is the
        API version. If the API ignores `seed`, say so in the docstring of your implementation
        and in the reproducibility report. Raises `GenerationError` on API failure."""
        raise NotImplementedError
