"""Synthetic images for tests (working test infrastructure, no files or network)."""

from __future__ import annotations

from PIL import Image, ImageDraw

from shelf_audit.models import PixelBox


def image_with_box(size: tuple[int, int], box: PixelBox) -> Image.Image:
    """White image with one filled black rectangle at `box`: a photo with known coordinates.

    `box` is half-open in pixels: the black pixels are exactly columns `x_min .. x_max - 1` and
    rows `y_min .. y_max - 1` (Pillow's `rectangle` includes its end point, hence the `- 1`).
    """
    img = Image.new("RGB", size, "white")
    ImageDraw.Draw(img).rectangle(
        (box.x_min, box.y_min, box.x_max - 1, box.y_max - 1), fill="black"
    )
    return img


def image_with_text(size: tuple[int, int], text: str) -> Image.Image:
    """White image with `text` printed on it (stands in for a photo with embedded instructions)."""
    img = Image.new("RGB", size, "white")
    ImageDraw.Draw(img).text((10, 10), text, fill="black")
    return img
