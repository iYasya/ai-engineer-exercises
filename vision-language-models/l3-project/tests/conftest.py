"""Fixtures. Tests never call a real model: use `FakeVlm` with scripted JSON replies."""

from __future__ import annotations

import pytest
from PIL import Image

from shelf_audit.models import PixelBox
from shelf_audit.testimages import image_with_box

KNOWN_BOX = PixelBox(x_min=200, y_min=100, x_max=600, y_max=400)


@pytest.fixture
def known_box() -> PixelBox:
    return KNOWN_BOX


@pytest.fixture
def known_photo() -> Image.Image:
    """4000x3000 photo with a black rectangle at `KNOWN_BOX`."""
    return image_with_box((4000, 3000), KNOWN_BOX)
