"""Reproducing a clip from its stored metadata and checking it against the original."""

from __future__ import annotations

from ad_clips.generator import VideoGenerator
from ad_clips.models import ClipMetadata, EnvironmentInfo, Frame

# The project asks for mean per-frame SSIM >= 0.99 to the original.
DEFAULT_SSIM_THRESHOLD = 0.99


def capture_environment(dtype: str) -> EnvironmentInfo:
    """Collect Python, library versions (torch, diffusers, transformers if installed, imported
    lazily), the GPU name (None without CUDA) and the dtype."""
    raise NotImplementedError


def environments_match(stored: EnvironmentInfo, current: EnvironmentInfo) -> bool:
    """True when library versions, GPU and dtype are all identical."""
    raise NotImplementedError


def frame_similarity(a: Frame, b: Frame) -> float:
    """SSIM of two frames of equal shape (1 = identical). Raises `ValueError` on a shape
    mismatch.

    Frames are H x W x 3 uint8 RGB, so colour matters: compute SSIM per colour channel and
    average the three (for example scikit-image `structural_similarity(a, b, channel_axis=-1,
    data_range=255)`), not on a grayscale conversion, which would hide colour drift. Say in
    the README which you chose."""
    raise NotImplementedError


def clip_similarity(original: list[Frame], reproduced: list[Frame]) -> float:
    """Mean per-frame SSIM. Raises `ValueError` if the frame counts differ."""
    raise NotImplementedError


def reproduce_and_check(
    generator: VideoGenerator,
    image: bytes,
    metadata: ClipMetadata,
    original: list[Frame],
    current_env: EnvironmentInfo,
    threshold: float = DEFAULT_SSIM_THRESHOLD,
) -> bool:
    """Regenerate with the stored model, seed and params and compare with `original`.

    `original` are the stored clip's frames, read back with `VideoEncoder.decode` from the file
    at `Job.video_path` (with a lossy codec, pass the regenerated frames through the same
    encode/decode round trip, or set `threshold` with that loss in mind).

    Raises `RuntimeError` if `current_env` does not match `metadata.environment` (do not claim
    reproducibility across environments) or if the image hash differs from
    `metadata.input_image_sha256`. Returns `clip_similarity(...) >= threshold`.
    """
    raise NotImplementedError
