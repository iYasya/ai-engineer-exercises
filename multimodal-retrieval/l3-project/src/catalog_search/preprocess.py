"""Image preprocessing. Index time and query time MUST call the same function."""

from __future__ import annotations

from PIL import Image


def load_image(data: bytes) -> Image.Image:
    """Decode bytes into an upright RGB image.

    Applies the EXIF orientation tag (`PIL.ImageOps.exif_transpose`), converts to RGB (palette,
    RGBA, CMYK, grayscale inputs), and returns a fully loaded image. Raises `ValueError` for
    bytes that are not an image (wrap `PIL.UnidentifiedImageError`).
    """
    raise NotImplementedError


def prepare_image(data: bytes) -> Image.Image:
    """The single entry point used by both `indexer.index_catalog` and `search` for photo queries:
    `load_image` followed by nothing model-specific (the embedder applies its own transform).

    Contract: the same bytes always give pixel-identical output, whichever caller asked."""
    raise NotImplementedError
