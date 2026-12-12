"""Dataset readers on tiny generated folders: no download, no network."""

from __future__ import annotations

import pytest

TODO = "write this test"


def test_load_pets_reads_official_trainval_and_test_lists() -> None:
    """Write two small list files under `tmp_path`; check breed, species and the split sizes."""
    pytest.skip(TODO)


def test_load_pets_raises_for_missing_list_file() -> None:
    pytest.skip(TODO)


def test_load_coco_cat_dog_keeps_only_images_with_cats_or_dogs_and_converts_to_xyxy() -> None:
    """Write a tiny `instances_val2017.json` under `tmp_path`; skip `iscrowd` boxes."""
    pytest.skip(TODO)
