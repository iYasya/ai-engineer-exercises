"""Data models shared by the whole service."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum

from pydantic import BaseModel, Field


class BoxFormat(StrEnum):
    """Coordinate system a model reports boxes in."""

    NORM_1000_YXYX = "norm_1000_yxyx"  # Gemini style: [ymin, xmin, ymax, xmax] on 0-1000
    ABS_SENT_XYXY = "abs_sent_xyxy"  # absolute pixels of the image the model was sent
    PIXEL_XYXY = "pixel_xyxy"  # absolute pixels of the original photo


@dataclass(frozen=True)
class PixelBox:
    """Box in pixels of the ORIGINAL photo, `x_min < x_max`, `y_min < y_max`, top-left origin."""

    x_min: float
    y_min: float
    x_max: float
    y_max: float


class RawItem(BaseModel):
    """One item exactly as the model returned it: box not converted yet."""

    product: str = Field(min_length=1)
    count: int = Field(ge=0)
    box: list[float] = Field(min_length=4, max_length=4)


class RawReport(BaseModel):
    """The JSON schema the model is asked to follow."""

    items: list[RawItem]


class ShelfItem(BaseModel):
    """A validated item with its box converted to original-photo pixels."""

    product: str
    count: int = Field(ge=0)
    x_min: float
    y_min: float
    x_max: float
    y_max: float


class ShelfReport(BaseModel):
    items: list[ShelfItem]
    model: str
    input_tokens: int = Field(ge=0)
    output_tokens: int = Field(ge=0)
    latency_s: float = Field(default=0.0, ge=0.0)  # wall time of all model calls for the photo
