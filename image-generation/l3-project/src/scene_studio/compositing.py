"""Keeping product pixels untouched."""

from __future__ import annotations

from PIL import Image


def composite_keep_product(
    original: Image.Image, generated: Image.Image, mask: Image.Image
) -> Image.Image:
    """Return `generated` where mask == 255 and `original` where mask == 0.

    Inputs: same-size images; `mask` mode "L" (255 regenerate, 0 keep). Soft edges (values between)
    are the learner's design decision: document how an anti-aliased edge is blended, and keep
    pixels with mask == 0 bit-identical to `original`.
    Raises: ValueError on size mismatch."""
    raise NotImplementedError


def product_pixel_diff(original: Image.Image, result: Image.Image, mask: Image.Image) -> int:
    """Number of channel values that differ between `original` and `result` inside the keep
    region (mask == 0). Zero means the product is untouched. Raises ValueError on size mismatch."""
    raise NotImplementedError
