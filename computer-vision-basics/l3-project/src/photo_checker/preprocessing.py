"""The ONE preprocessing used by training and serving (the project requires tensor equality)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

from PIL import Image

if TYPE_CHECKING:
    import torch


@dataclass(frozen=True, slots=True)
class PreprocessSpec:
    """Resize target and normalisation. Fill mean/std from the pretrained model's config
    (for timm: `model.pretrained_cfg`), do not guess them."""

    size: tuple[int, int]  # (height, width) fed to the model
    mean: tuple[float, float, float]
    std: tuple[float, float, float]


@dataclass(frozen=True, slots=True)
class ResizeInfo:
    """What `preprocess` did geometrically, so boxes can be mapped back (see `coords.py`)."""

    original_size: tuple[int, int]  # (height, width) after EXIF orientation
    model_size: tuple[int, int]  # (height, width) of the tensor
    scale_x: float
    scale_y: float
    pad_left: float = 0.0  # non-zero only if you letterbox
    pad_top: float = 0.0


def load_image(data: bytes) -> Image.Image:
    """Decode bytes into an RGB image with the EXIF orientation applied.

    Raises `ValueError` for bytes that are not a decodable image. The result never carries an
    orientation tag that still needs applying; palette / RGBA / greyscale inputs become RGB.
    """
    raise NotImplementedError


def preprocess(image: Image.Image, spec: PreprocessSpec) -> tuple[torch.Tensor, ResizeInfo]:
    """RGB image -> float32 tensor `(3, H, W)`, resized and normalised per `spec`, plus the
    geometry needed to map model-space boxes back to the image. Imports torch lazily."""
    raise NotImplementedError
