"""Encoders behind Protocols. `HashingEmbedder` is working test infrastructure; the real
open_clip encoder is yours to write."""

from __future__ import annotations

import hashlib
import io
from collections.abc import Callable, Sequence
from typing import Any, Protocol

import numpy as np
from PIL import Image

from catalog_search.models import Vector


class MultimodalEmbedder(Protocol):
    """A joint text/image space (CLIP, SigLIP 2). Every vector is L2-normalised."""

    @property
    def dim(self) -> int: ...

    def embed_images(self, images: Sequence[Image.Image]) -> list[Vector]:
        """Embeds upright RGB images from `preprocess.prepare_image`; applies its own transform."""
        ...

    def embed_texts(self, texts: Sequence[str]) -> list[Vector]: ...


class TextEmbedder(Protocol):
    """A text model for VLM captions; its space is separate from the image index.

    Real adapter: a second `OpenClipEmbedder` satisfies this protocol through its text tower.
    It must be multilingual (the SigLIP 2 model, or a multilingual text model) so Ukrainian
    queries match English captions, and mind its context limit (short for SigLIP 2, about 64
    tokens): keep captions short or split them, and document the choice."""

    @property
    def dim(self) -> int: ...

    def embed_texts(self, texts: Sequence[str]) -> list[Vector]: ...


def _unit(v: Vector) -> Vector:
    n = float(np.linalg.norm(v))
    return v if n == 0.0 else (v / n).astype(np.float32)


class HashingEmbedder:
    """Deterministic fake for tests, implements both protocols. Text = hashed bag of lowercase
    words; image = 8x8 grayscale thumbnail. The text and image spaces are NOT aligned (this fake
    cannot answer text-to-image queries); tests that need an aligned pair build vectors by hand."""

    def __init__(self, dim: int = 64) -> None:
        self._dim = dim
        self.image_calls: list[tuple[int, int]] = []
        """Sizes of every image it was asked to embed, to assert preprocessing."""

    @property
    def dim(self) -> int:
        return self._dim

    def embed_images(self, images: Sequence[Image.Image]) -> list[Vector]:
        out: list[Vector] = []
        for img in images:
            self.image_calls.append(img.size)
            thumb = np.asarray(img.convert("L").resize((8, 8)), dtype=np.float32).ravel()
            vec = np.zeros(self._dim, dtype=np.float32)
            vec[: min(self._dim, thumb.size)] = thumb[: self._dim] - thumb.mean()
            out.append(_unit(vec))
        return out

    def embed_texts(self, texts: Sequence[str]) -> list[Vector]:
        out: list[Vector] = []
        for text in texts:
            vec = np.zeros(self._dim, dtype=np.float32)
            for word in text.lower().split():
                h = int.from_bytes(hashlib.sha256(word.encode()).digest()[:4], "big")
                vec[h % self._dim] += 1.0
            out.append(_unit(vec))
        return out


# Inverse of the transpose `PIL.ImageOps.exif_transpose` applies for each EXIF orientation.
_STORE_AS: dict[int, Image.Transpose] = {
    2: Image.Transpose.FLIP_LEFT_RIGHT,
    3: Image.Transpose.ROTATE_180,
    4: Image.Transpose.FLIP_TOP_BOTTOM,
    5: Image.Transpose.TRANSPOSE,
    6: Image.Transpose.ROTATE_90,
    7: Image.Transpose.TRANSVERSE,
    8: Image.Transpose.ROTATE_270,
}


def make_test_image(shade: int, size: tuple[int, int] = (64, 48), orientation: int = 1) -> bytes:
    """A JPEG of a two-axis gradient starting at `shade`, `size` = upright (width, height),
    saved like a camera does: the pixels are stored rotated/flipped and the EXIF `orientation`
    tag (1-8) says how to turn them back. Honouring the tag gives the same upright gradient for
    every orientation (near-identical, not bit-identical: JPEG); ignoring it gives a rotated or
    mirrored image. Test infrastructure."""
    if orientation not in range(1, 9):
        raise ValueError(f"EXIF orientation must be 1-8, got {orientation}")
    img = Image.new("RGB", size)
    for x in range(size[0]):
        v = (shade + x * 3) % 256
        for y in range(size[1]):
            # Red/green vary along x, blue along y: every flip and rotation changes the pixels.
            img.putpixel((x, y), (v, 255 - v, (shade + y * 5) % 256))
    if orientation in _STORE_AS:
        img = img.transpose(_STORE_AS[orientation])
    exif = Image.Exif()
    exif[0x0112] = orientation
    buf = io.BytesIO()
    img.save(buf, format="JPEG", exif=exif)
    return buf.getvalue()


class OpenClipEmbedder:
    """`MultimodalEmbedder` over open_clip with a multilingual SigLIP 2 model (the names come from
    `config.Settings`, for example `ViT-B-16-SigLIP2`). English-only models such as `ViT-B-32` /
    `laion2b_s34b_b79k` cannot serve the Ukrainian queries.

    Needs the `ml` extra. Import `open_clip` and `torch` inside `__init__` (never at module
    level). It exposes the model's OWN eval transform through `transform`, and `embed_images`
    applies exactly that transform to the upright images `preprocess.prepare_image` returns, so
    index time and query time share one path: `prepare_image` -> `embed_images`. Never downloads
    at import.
    """

    def __init__(self, model_name: str, pretrained: str, device: str = "cpu") -> None:
        raise NotImplementedError

    @property
    def dim(self) -> int:
        raise NotImplementedError

    @property
    def transform(self) -> Callable[[Image.Image], Any]:
        """The open_clip eval transform (PIL image -> tensor). `Any` because torch is
        optional; narrow it when you implement."""
        raise NotImplementedError

    def embed_images(self, images: Sequence[Image.Image]) -> list[Vector]:
        raise NotImplementedError

    def embed_texts(self, texts: Sequence[str]) -> list[Vector]:
        """Ukrainian queries must go through the model's tokenizer unchanged; document how the
        model copes (the eval will show it)."""
        raise NotImplementedError
