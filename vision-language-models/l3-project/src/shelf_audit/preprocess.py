"""Preprocessing policies: resize, crop, tiles. Each keeps the geometry to map boxes back."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

from PIL import Image


@dataclass(frozen=True)
class PreprocessPolicy:
    """How a photo is prepared before it is sent.

    `kind`: "full" (the whole photo, longest side capped at `max_side` when set, for example the
    model's own limit from `claude_fit_size`), "resize" (longest side forced to `max_side`),
    "tiles" (a `rows` x `cols` grid with `overlap` pixels of overlap between neighbours; the
    project compares 2x2) or "ground_then_crop" (two calls: the model first locates the products
    on a resized full photo, then each located region is cropped from the ORIGINAL photo with
    `crop_regions` and counted; `ShelfAuditor.audit` runs the two steps, `prepare` returns only
    the first image). `name` identifies the policy in eval reports and in the policy table.
    """

    name: str
    kind: Literal["full", "resize", "tiles", "ground_then_crop"]
    max_side: int | None = None
    rows: int = 1
    cols: int = 1
    overlap: int = 0


@dataclass(frozen=True)
class PreparedImage:
    """One image to send, plus how it sits in the original photo."""

    image: Image.Image
    offset: tuple[int, int]  # (x, y) of the covered region's top-left corner in the photo
    original_size: tuple[int, int]  # (width, height) of the original photo
    region_size: tuple[int, int]  # (width, height) of the covered region, before any resize

    @property
    def sent_size(self) -> tuple[int, int]:
        return self.image.size


def prepare(photo: Image.Image, policy: PreprocessPolicy) -> list[PreparedImage]:
    """Apply `policy` to `photo`; returns one `PreparedImage` per image to send.

    Each result records the region of the photo it shows (`offset`, `region_size`); a full or
    resized photo has offset `(0, 0)` and `region_size == original_size`.

    A resize keeps the aspect ratio and never upscales. Tiles cover the whole photo with the
    configured overlap and each tile records its `offset`. Raises `ValueError` for an
    impossible policy (rows/cols < 1, overlap larger than a tile, `max_side` < 1).
    """
    raise NotImplementedError


def crop_regions(
    photo: Image.Image, boxes: list[tuple[float, float, float, float]], margin: float = 0.1
) -> list[PreparedImage]:
    """Second step of the "ground_then_crop" policy: one `PreparedImage` per original-pixel box,
    cut from the full-resolution `photo` with `margin` (a fraction of the box size) on every
    side, clipped to the photo. Each result records its `offset` and `region_size`, so boxes the
    model returns for a crop map back to the original photo. Raises `ValueError` for a box with
    no area inside the photo."""
    raise NotImplementedError


def merge_tile_items(
    items: list[tuple[str, int, tuple[float, float, float, float]]],
) -> list[tuple[str, int, tuple[float, float, float, float]]]:
    """Merge `(product, count, original-pixel box)` results from several tiles into one list.

    Duplicates caused by tile overlap (same product, IoU above a threshold you choose and document)
    must be counted once; counts of non-overlapping boxes add up.
    """
    raise NotImplementedError


def claude_fit_size(
    width: int, height: int, max_edge: int = 2576, max_visual_tokens: int = 4784
) -> tuple[int, int]:
    """The size Claude would resize a `width` x `height` image to before looking at it.

    An image costs `ceil(w / 28) * ceil(h / 28)` visual tokens. If both sides (rounded up to a
    multiple of 28) are within `max_edge` and the token count is within `max_visual_tokens`, the
    size is returned unchanged; otherwise the largest aspect-preserving size that fits both
    limits. Defaults are the high-resolution tier of Claude 4.7 and later (`claude-opus-5-5`);
    older models use 1568 / 1568. Boxes Claude returns are in pixels of THIS size, so either send
    images already at this size or rescale the boxes. Raises `ValueError` for a side < 1.
    """
    raise NotImplementedError


def estimate_cost_usd(
    input_tokens: int, output_tokens: int, usd_per_mtok_in: float, usd_per_mtok_out: float
) -> float:
    """Cost of one call. Prices are explicit inputs you copy from the provider's price page."""
    raise NotImplementedError
