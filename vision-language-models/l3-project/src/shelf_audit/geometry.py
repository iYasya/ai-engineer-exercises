"""Box conversion and overlap. Pure functions."""

from __future__ import annotations

from collections.abc import Sequence

from shelf_audit.models import BoxFormat, PixelBox


def to_original_pixels(
    raw: Sequence[float],
    fmt: BoxFormat,
    original_size: tuple[int, int],
    sent_size: tuple[int, int],
    offset: tuple[int, int] = (0, 0),
    region_size: tuple[int, int] | None = None,
) -> PixelBox:
    """Convert a model box into pixels of the original photo.

    `raw` has 4 numbers in the order `fmt` defines. All sizes are `(width, height)`.
    `sent_size` is the size of the image the model actually saw. That image shows the region of
    the original photo whose top-left corner is `offset` (`(x, y)`) and whose size is
    `region_size` (None = the whole photo, `original_size`). So a downscaled full photo has
    `region_size == original_size != sent_size`, an unscaled tile has
    `region_size == sent_size` and a non-zero `offset`, and a downscaled tile has both:
    scale by `region_size / sent_size`, then shift by `offset`. `PIXEL_XYXY` boxes are already
    in original pixels and are only clamped.

    The result is clamped to `original_size` and normalised so min < max.
    Raises `ValueError` for a wrong number of values, non-finite numbers, a region that does not
    lie inside the photo, or a box with zero area after clamping.
    """
    raise NotImplementedError


def iou(a: PixelBox, b: PixelBox) -> float:
    """Intersection over union in [0, 1]; 0.0 when the boxes do not overlap or a union is empty."""
    raise NotImplementedError
