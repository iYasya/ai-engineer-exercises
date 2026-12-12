"""Marking outputs as AI-generated. A real C2PA manifest (c2pa-python) is an optional upgrade;
the baseline is PNG text metadata."""

from __future__ import annotations

from PIL import Image


def mark_ai_generated(image: Image.Image, *, generator: str, image_id: str) -> bytes:
    """Encode `image` as PNG bytes carrying metadata that says it is AI-generated: at least a
    machine-readable flag, the generator name and the image_id. Pixels are unchanged."""
    raise NotImplementedError


def read_ai_marking(png: bytes) -> dict[str, str]:
    """Return the marking written by `mark_ai_generated`; empty dict when there is none."""
    raise NotImplementedError
