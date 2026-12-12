"""Box coordinate mapping (pure Python, no torch)."""

from __future__ import annotations

from photo_checker.models import Box
from photo_checker.preprocessing import ResizeInfo


def to_original_coords(box: Box, info: ResizeInfo) -> Box:
    """Map a box from model-input pixels back to the original (EXIF-oriented) image.

    Undoes padding then scaling, then clips to the original image bounds. A box that is fully
    outside the image after clipping raises `ValueError`.
    """
    raise NotImplementedError


def iou(a: Box, b: Box) -> float:
    """Intersection over union of two `xyxy` boxes; 0.0 when they do not overlap or when the
    union is empty."""
    raise NotImplementedError
