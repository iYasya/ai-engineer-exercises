"""Working fixtures, no network and no torch needed: `make_jpeg` builds a small JPEG (optionally
with an EXIF orientation tag), `checker` wraps the fakes in a `PhotoChecker`, `pet_records`
gives labelled Pets-like photos of several breeds."""

from __future__ import annotations

import io
from collections.abc import Callable

import pytest
from PIL import Image

from photo_checker.fakes import FakeClassifier, FakeDetector
from photo_checker.inference import PhotoChecker
from photo_checker.models import DetectionLabel, PhotoRecord

ORIENTATION_TAG = 0x0112


@pytest.fixture
def make_jpeg() -> Callable[..., bytes]:
    def build(width: int = 120, height: int = 80, orientation: int | None = None) -> bytes:
        image = Image.new("RGB", (width, height), (200, 30, 30))
        image.paste((30, 30, 200), (0, 0, width // 2, height // 2))  # asymmetric on purpose
        exif = Image.Exif()
        if orientation is not None:
            exif[ORIENTATION_TAG] = orientation
        buffer = io.BytesIO()
        image.save(buffer, format="JPEG", exif=exif)
        return buffer.getvalue()

    return build


@pytest.fixture
def checker() -> PhotoChecker:
    return PhotoChecker(FakeClassifier(), FakeDetector())


BREEDS = [
    ("Abyssinian", DetectionLabel.CAT),
    ("Bengal", DetectionLabel.CAT),
    ("Birman", DetectionLabel.CAT),
    ("Beagle", DetectionLabel.DOG),
    ("Boxer", DetectionLabel.DOG),
    ("Pug", DetectionLabel.DOG),
]


@pytest.fixture
def pet_records() -> list[PhotoRecord]:
    """60 photos: 6 breeds (3 cat, 3 dog) with 10 photos each."""
    return [
        PhotoRecord(path=f"{breed}_{n}.jpg", breed=breed, species=species)
        for breed, species in BREEDS
        for n in range(10)
    ]
